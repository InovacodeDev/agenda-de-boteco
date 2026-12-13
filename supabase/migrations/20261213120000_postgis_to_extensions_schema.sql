-- Plano B: move o PostGIS do schema public para o schema extensions.
-- Fecha o alerta rls_disabled_in_public (public.spatial_ref_sys) de vez.
--
-- Por que: o diagnóstico de 13/12 mostrou que public.spatial_ref_sys é do
-- supabase_admin, então o postgres não consegue ligar RLS nem revogar os
-- GRANTs de anon/authenticated nela (a migração 20261201120000 abortou).
-- Com o PostGIS em extensions, a tabela sai do schema exposto pela API.
--
-- O PostGIS não aceita ALTER EXTENSION ... SET SCHEMA, então o caminho é
-- remover e recriar a extensão. Antes disso tiramos tudo que depende dela
-- (função de proximidade, trigger de location, índice GIST) e guardamos o
-- conteúdo de establishments.location como WKB (bytea), sem perder dado e
-- sem disparar triggers nem eventos de Realtime por linha.
--
-- Tudo roda numa transação. Se qualquer passo falhar (por exemplo, o
-- Supabase recusar o DROP EXTENSION, ou existir algo fora do repo que
-- dependa do PostGIS), nada muda. O DROP EXTENSION é sem CASCADE de
-- propósito: se aparecer dependência desconhecida, ele falha e diz qual é.
--
-- Faça backup antes (Database > Backups) e rode fora de horário de pico:
-- a busca "perto de mim" fica indisponível durante a transação.

BEGIN;

-- 0) Só segue se o PostGIS ainda estiver em public.
DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_extension
    WHERE extname = 'postgis' AND extnamespace = 'public'::regnamespace
  ) THEN
    RAISE EXCEPTION 'postgis não está no schema public; nada a fazer.';
  END IF;
END
$$;

-- 1) Remove o que depende do PostGIS.
DROP FUNCTION public.nearby_establishments(double precision, double precision, double precision, integer);
DROP TRIGGER trg_update_establishment_location ON public.establishments;
DROP FUNCTION public.update_establishment_location();
DROP INDEX public.establishments_location_idx;

-- 2) Guarda location como WKB (SRID 4326 é o padrão de geography).
ALTER TABLE public.establishments
  ALTER COLUMN location TYPE bytea USING public.st_asbinary(location);

-- 3) Recria o PostGIS no schema extensions.
DROP EXTENSION postgis;
CREATE EXTENSION postgis WITH SCHEMA extensions;

-- A RPC de proximidade roda como anon/authenticated e o trigger roda como quem
-- escreve em establishments: os dois precisam enxergar o schema extensions.
-- No Supabase esse GRANT costuma já existir; repetir não faz mal.
GRANT USAGE ON SCHEMA extensions TO anon, authenticated, service_role;

-- 4) Volta location para geography, agora do schema extensions.
ALTER TABLE public.establishments
  ALTER COLUMN location TYPE extensions.geography(Point, 4326)
  USING extensions.st_geogfromwkb(location)::extensions.geography(Point, 4326);

CREATE INDEX establishments_location_idx
  ON public.establishments USING GIST (location);

-- 5) Trigger de location, agora com search_path fixo.
CREATE FUNCTION public.update_establishment_location()
RETURNS TRIGGER
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
  IF NEW.lat IS NOT NULL AND NEW.lng IS NOT NULL THEN
    NEW.location := extensions.st_setsrid(extensions.st_point(NEW.lng, NEW.lat), 4326)::extensions.geography;
  ELSE
    NEW.location := NULL;
  END IF;
  RETURN NEW;
END;
$$;

CREATE TRIGGER trg_update_establishment_location
BEFORE INSERT OR UPDATE ON public.establishments
FOR EACH ROW
EXECUTE FUNCTION public.update_establishment_location();

-- 6) RPC de proximidade, igual a 20260928120000_external_ids.sql, trocando
--    public.st_* / public.geography por extensions.*.
CREATE FUNCTION public.nearby_establishments(
  origin_lat double precision,
  origin_lng double precision,
  radius_km double precision,
  max_results integer
)
RETURNS TABLE (
  id text,
  external_id uuid,
  name text,
  description text,
  logo_url text,
  cover_url text,
  address text,
  neighborhood text,
  city_id text,
  lat double precision,
  lng double precision,
  location extensions.geography(Point, 4326),
  whatsapp text,
  instagram text,
  opening_hours text,
  menu_items jsonb,
  price_range public.price_range_enum,
  ambiance text,
  rating_avg numeric(3, 2),
  rating_count integer,
  attributes public.establishment_attribute_enum[],
  slug text,
  distance_km double precision
)
LANGUAGE sql
STABLE
SET search_path = ''
AS $$
  SELECT
    e.id,
    e.external_id,
    e.name,
    e.description,
    e.logo_url,
    e.cover_url,
    e.address,
    e.neighborhood,
    e.city_id,
    e.lat,
    e.lng,
    e.location,
    e.whatsapp,
    e.instagram,
    e.opening_hours,
    e.menu_items,
    e.price_range,
    e.ambiance,
    e.rating_avg,
    e.rating_count,
    e.attributes,
    e.slug,
    extensions.st_distance(
      e.location,
      extensions.st_setsrid(extensions.st_point(origin_lng, origin_lat), 4326)::extensions.geography
    ) / 1000.0 AS distance_km
  FROM public.establishments e
  WHERE e.location IS NOT NULL
    AND extensions.st_dwithin(
      e.location,
      extensions.st_setsrid(extensions.st_point(origin_lng, origin_lat), 4326)::extensions.geography,
      radius_km * 1000
    )
  ORDER BY distance_km ASC
  LIMIT max_results;
$$;

GRANT EXECUTE ON FUNCTION public.nearby_establishments(double precision, double precision, double precision, integer) TO anon, authenticated, service_role;

-- 7) Verificação: nenhuma tabela do public sem RLS e spatial_ref_sys fora do public.
DO $$
DECLARE
  abertas text;
BEGIN
  SELECT string_agg(c.relname, ', ') INTO abertas
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
  WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND NOT c.relrowsecurity;

  IF abertas IS NOT NULL THEN
    RAISE EXCEPTION 'Ainda há tabela em public sem RLS: %', abertas;
  END IF;

  IF NOT has_schema_privilege('anon', 'extensions', 'USAGE')
     OR NOT has_schema_privilege('authenticated', 'extensions', 'USAGE') THEN
    RAISE EXCEPTION 'anon/authenticated sem USAGE no schema extensions; a busca por proximidade quebraria.';
  END IF;

  IF to_regclass('extensions.spatial_ref_sys') IS NULL THEN
    RAISE EXCEPTION 'extensions.spatial_ref_sys não existe; PostGIS não foi recriado em extensions.';
  END IF;

  RAISE NOTICE 'OK: PostGIS em extensions, nenhuma tabela de public sem RLS.';
END
$$;

COMMIT;
