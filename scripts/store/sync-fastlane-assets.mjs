import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '../..');
const ASSETS_ROOT = path.join(REPO_ROOT, 'docs', 'store-assets');
const FASTLANE_ROOT = path.join(REPO_ROOT, 'fastlane');

const APPS = [
  { key: 'mobile', assetSlug: 'agenda-de-boteco' },
  { key: 'mobile-client', assetSlug: 'agenda-de-boteco-painel' },
];

function resetDir(dir) {
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
}

function listPngs(dir) {
  if (!fs.existsSync(dir)) {
    throw new Error(`Diretório de imagens ausente: ${dir}`);
  }
  const files = fs
    .readdirSync(dir)
    .filter((name) => name.toLowerCase().endsWith('.png'))
    .sort();
  if (files.length === 0) {
    throw new Error(`Nenhum PNG encontrado em: ${dir}`);
  }
  return files;
}

function copyPngs(srcDir, dstDir, prefix = '') {
  const files = listPngs(srcDir);
  fs.mkdirSync(dstDir, { recursive: true });
  for (const file of files) {
    fs.copyFileSync(path.join(srcDir, file), path.join(dstDir, `${prefix}${file}`));
  }
  return files.length;
}

function syncApp({ key, assetSlug }) {
  const srcBase = path.join(ASSETS_ROOT, assetSlug);
  const androidImages = path.join(FASTLANE_ROOT, 'metadata', key, 'android', 'pt-BR', 'images');
  const iosScreenshots = path.join(FASTLANE_ROOT, 'screenshots', key, 'pt-BR');

  resetDir(androidImages);
  resetDir(iosScreenshots);

  fs.copyFileSync(
    path.join(srcBase, 'play-store', 'icone-512x512.png'),
    path.join(androidImages, 'icon.png'),
  );
  fs.copyFileSync(
    path.join(srcBase, 'play-store', 'grafico-destaque-1024x500.png'),
    path.join(androidImages, 'featureGraphic.png'),
  );

  const playPhone = copyPngs(
    path.join(srcBase, 'play-store', 'screenshots-celular'),
    path.join(androidImages, 'phoneScreenshots'),
  );
  const playSeven = copyPngs(
    path.join(srcBase, 'play-store', 'screenshots-tablet'),
    path.join(androidImages, 'sevenInchScreenshots'),
  );
  const playTen = copyPngs(
    path.join(srcBase, 'play-store', 'screenshots-tablet'),
    path.join(androidImages, 'tenInchScreenshots'),
  );
  const iosPhone = copyPngs(
    path.join(srcBase, 'app-store', 'iphone-6.9'),
    iosScreenshots,
    'iphone_',
  );
  const iosIpad = copyPngs(
    path.join(srcBase, 'app-store', 'ipad-13'),
    iosScreenshots,
    'ipad_',
  );

  process.stdout.write(
    `[fastlane-sync] ${key}: icon+feature, play(${playPhone} phone, ${playSeven} 7", ${playTen} 10"), ios(${iosPhone} iPhone 6.9", ${iosIpad} iPad 13")\n`,
  );
}

for (const app of APPS) {
  syncApp(app);
}
