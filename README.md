# RasterPDF

[![build](https://github.com/firice/rasterpdf/actions/workflows/ci.yml/badge.svg)](https://github.com/firice/rasterpdf/actions/workflows/ci.yml)
[![stars](https://img.shields.io/github/stars/firice/rasterpdf?style=flat-square&color=4f8cff&label=stars&v=1)](https://github.com/firice/rasterpdf/stargazers)
[![forks](https://img.shields.io/github/forks/firice/rasterpdf?style=flat-square&color=8b5cf6&label=forks)](https://github.com/firice/rasterpdf/forks)
[![issues](https://img.shields.io/github/issues/firice/rasterpdf?style=flat-square&label=issues)](https://github.com/firice/rasterpdf/issues)
[![last commit](https://img.shields.io/github/last-commit/firice/rasterpdf?style=flat-square&label=last%20commit)](https://github.com/firice/rasterpdf/commits)
[![license](https://img.shields.io/badge/license-MITNC--1.1-34d399?style=flat-square)](LICENSE)
[![image](https://img.shields.io/badge/ghcr.io-image-4f8cff?style=flat-square&logo=docker&logoColor=white)](https://github.com/firice/rasterpdf/pkgs/container/rasterpdf)
[![platform](https://img.shields.io/badge/platform-amd64%20%7C%20arm64-lightgrey?style=flat-square)](https://github.com/firice/rasterpdf/pkgs/container/rasterpdf)
[![linux.do](https://img.shields.io/badge/community-linux.do-0f172a?style=flat-square)](https://linux.do)

> 把 PDF 每一页重新渲染成一张高分辨率图片，再生成全新的 PDF。

这是一个跨平台的本地工具。它不上传 PDF，不保留原文字层、字体、矢量对象、表单、链接、脚本或附件。输出 PDF 的每一页只绘制一张整页图片。

## 界面预览

![拖入 PDF 文件](docs/01-home.jpg)

![输出设置](docs/02-settings.jpg)

![转换结果](docs/03-result.jpg)

## 特点

- 浏览器本地处理，文件不会上传到第三方服务；
- 默认 300 DPI + PNG 无损编码，支持 150、200、300、450、600 DPI；
- 支持 PNG、JPEG、JPEG 质量、页面范围和可见批注渲染；
- 每页按所选 DPI 直接渲染，不使用缩略图或低清截图；
- 支持 Windows、macOS、Linux，以及 Chrome、Edge、Firefox、Safari；
- 支持批量 PDF、停止处理、密码 PDF 和重复文件名保护；
- 提供本地启动脚本、Docker 和 GHCR 多架构镜像。

## 跑起来

### Docker

Docker 只负责托管静态页面，PDF 仍然在你的浏览器中处理：

```bash
docker compose up -d
```

打开 <http://127.0.0.1:8080>。修改端口：

```bash
PDF_IMAGE_PORT=9000 docker compose up -d
```

### GHCR 镜像

```bash
docker login ghcr.io
IMAGE_OWNER=firice docker compose -f docker-compose.ghcr.yml up -d
```

镜像发布后也可以直接运行：

```bash
docker run --rm -p 8080:80 ghcr.io/firice/rasterpdf:latest
```

> GHCR package 的公开状态由仓库设置决定。遇到 `401 Unauthorized` 时，先执行 `docker login ghcr.io`，或在 GitHub Packages 设置中将 package 改为 Public。

### 不用 Docker

#### macOS

双击 `start.command`。如果系统提示权限不足：

```bash
chmod 755 start.command
./start.command
```

#### Linux

```bash
chmod 755 start.sh
./start.sh
```

#### Windows

双击 `start.bat`。需要 Python 3.7 或更高版本。

也可以手动启动：

```bash
python3 start.py --no-browser
```

启动器会在 `8765-8790` 之间选择可用端口，并把完整 URL 打印到终端。浏览器没有自动打开时，复制该 URL 到浏览器即可。

## 使用设置

| 设置 | 默认值 | 说明 |
|---|---:|---|
| 渲染分辨率 | 300 DPI | DPI 越高，细节越多，文件和内存占用也越大 |
| 图片编码 | PNG | 无损，适合文字、线条和扫描文档 |
| JPEG 质量 | 95 | 选择 JPEG 时生效，适合照片或需要缩小文件的情况 |
| 页面范围 | 全部 | 例如 `1-3,5,8-10` |
| 可见批注 | 开启 | 将可见批注和表单外观绘制进页面图片 |
| 输出后缀 | `_纯图片` | 清空后缀会使用原 PDF 文件名 |

### 清晰度

- 300 DPI 下，A4 页面约为 2480 × 3508 像素；
- 600 DPI 下，A4 页面约为 4961 × 7016 像素；
- 工具会限制单页尺寸、像素数和 Canvas 内存预算，超过限制会要求降低 DPI；
- 默认 PNG 使用无损压缩，输出 PDF 中的图片像素尺寸与所选 DPI 一致。

## 工作方式

```text
输入 PDF
  -> PDF.js 逐页按 DPI 渲染到 Canvas
  -> PNG 或 JPEG 编码
  -> pdf-lib 创建全新 PDF 页面
  -> 每页只绘制一张整页图片
  -> 浏览器下载输出 PDF
```

输出文件不会继承原 PDF 的文字层、字体、矢量绘图、表单字段、链接、脚本或附件。

## 隐私和边界

- PDF 在浏览器内存中处理，不会上传到本项目服务器；
- Docker 容器只提供 HTML、PDF.js、pdf-lib、CMap 和标准字体静态资源；
- 启动脚本默认只监听 `127.0.0.1`；
- 本项目不提供云端转换 API，也不保存上传文件；
- 纯 XFA PDF 会明确提示不支持，避免生成内容空白的文件；
- 浏览器下载文件名冲突时，浏览器可能自动添加 `(1)` 等序号。

## 已知限制

- 600 DPI 和多页大 PDF 会占用较多浏览器内存；
- 文字识别、搜索、复制和辅助阅读能力不会保留；
- PDF 的交互式表单、链接、书签、附件和脚本不会保留；
- 可见批注会尽量渲染为图片，复杂或纯 XFA 表单可能不支持；
- 直接双击 HTML 可以运行，但推荐使用本地启动脚本或 Docker，以确保 PDF.js worker、CMap 和字体资源正常加载。

## 开发和校验

```bash
python3 -m py_compile start.py
sh -n start.sh start.command
docker build -t rasterpdf:local .
```

GitHub Actions 会自动执行 Python、Shell、HTML JavaScript 检查，并构建 Docker 镜像。推送到 `main` 或 `v*` tag 时，Docker workflow 会发布 `linux/amd64` 和 `linux/arm64` 镜像到 GHCR。

## 项目结构

```text
rasterpdf.html       浏览器工具页面
docs/                        README 界面截图
start.py                       本地 HTTP 启动器
start.bat                      Windows 启动脚本
start.command                  macOS 启动脚本
start.sh                       Linux 启动脚本
Dockerfile                     nginx 静态镜像
docker-compose.yml             本地构建启动
docker-compose.ghcr.yml        GHCR 镜像启动
vendor/                        PDF.js、pdf-lib、CMap 和标准字体
.github/workflows/             CI 和 Docker 发布流程
```

## Star 曲线

[![Star History Chart](https://api.star-history.com/svg?repos=firice/rasterpdf&type=Date)](https://star-history.com/#firice/rasterpdf&Date)

## 致谢

感谢 [LINUX DO](https://linux.do) 社区 —— 项目的想法、测试和反馈都来自那里的讨论。

## 许可证

MIT + No Capture License (MITNC-1.1)，详见 [LICENSE](LICENSE)。该许可证是 source-available license，不是 OSI Open Source；其中 `NC` 表示 No Capture，不是 NonCommercial。
