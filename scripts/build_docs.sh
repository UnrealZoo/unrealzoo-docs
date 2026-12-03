#!/bin/bash
# 构建文档前先过媒体完整性关卡：任一媒体损坏/缺失 → 直接失败，不产出 site/
#
# 用法：
#   scripts/build_docs.sh              # 校验 + 构建
#   scripts/build_docs.sh --check-only # 只校验
#
# 背景：2026-11-24 一批被截断的媒体一路提交并发布，根因是没有任何下载/构建路径
# 会调用完整性校验。现在这里是唯一强制关卡。

set -euo pipefail
cd "$(dirname "$0")/.."

PY=python3
ASSETS_EN=docs/en/assets
ASSETS_ZH=docs/zh/assets
ASSETS_ARCHIVE=docs/en/notion/assets
ASSETS_SHARED=docs/assets

echo "==> [0/4] 文档与本地工具回归测试"
$PY -m unittest discover -s tests
$PY -m unittest discover -s tools -p 'notion*_test.py'

echo "==> [1/4] 媒体完整性关卡"
$PY tools/verify_media.py --asset-dir "$ASSETS_EN" --asset-dir "$ASSETS_ZH" --asset-dir "$ASSETS_ARCHIVE" --asset-dir "$ASSETS_SHARED"

if [ "${1:-}" = "--check-only" ]; then
  echo "==> 只校验模式，跳过构建"
  exit 0
fi

echo "==> [2/4] 构建静态站点"
$PY -m mkdocs build

echo "==> [3/4] 构建后资源引用自检"
$PY tools/check_asset_refs.py || {
  echo "!! 构建产物存在失效资源引用，构建视为失败" >&2
  exit 1
}

echo "==> [4/4] 页面链接、锚点与标题自检"
$PY tools/check_site.py

echo "==> OK：媒体关卡通过，站点已构建到 site/"
