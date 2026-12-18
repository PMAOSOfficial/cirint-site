# cirint.com 网站

Circuit Intelligence 官网 https://cirint.com 的源码。纯静态网站，中英双语，用 GitHub Pages 托管，没有任何第三方依赖，只需要 Python 3。

---

## 1. 五分钟上手

```bash
git clone https://github.com/pingwang365/cirint-site
cd cirint-site
# 改 content.py 里的文案
python3 build.py                 # 重新生成所有 HTML
python3 -m http.server 8000      # 本地预览：打开 http://localhost:8000
git add -A && git commit -m "说明改了什么" && git push
```

推送到 `main` 后，GitHub Pages 会自动发布，一两分钟后 cirint.com 上就能看到。**没有测试环境，推送即上线**，所以推送前务必本地预览一遍。

## 2. 目录结构

| 文件 / 目录 | 作用 | 要不要手改 |
|---|---|---|
| `content.py` | **所有文案**：首页、研究文章、加入我们、404，中英文各一份 | ✅ 日常只改这里 |
| `build.py` | 生成器：读 `content.py`，输出全部 HTML 和 `sitemap.xml` | 改版式、加新页面类型时才动 |
| `assets/style.css` | 全站样式（自动适配浅色 / 深色模式和手机） | 改视觉时动 |
| `favicon.svg` | 网站图标 / Logo | 很少动 |
| `index.html`、`research/`、`join/`、`zh/`、`404.html`、`sitemap.xml` | **生成出来的文件** | ❌ 不要手改，下次 build 会被覆盖 |
| `CNAME` | 告诉 GitHub Pages 用 cirint.com 这个域名 | ❌ 不要删 |
| `.nojekyll` | 让 GitHub Pages 原样发布，不做 Jekyll 处理 | ❌ 不要删 |
| `robots.txt` | 搜索引擎抓取规则 | 很少动 |

网址结构：英文在根目录 `/`，中文在 `/zh/`，两边路径一一对应（例如 `/research/why-it-compounds/` ↔ `/zh/research/why-it-compounds/`）。右上角的语言切换按钮就是按这个对应关系跳转的。

## 3. 常见修改

### 改首页文案
`content.py` → `PAGES["home"]["en"]` 和 `PAGES["home"]["zh"]`：标题 `headline`、介绍 `intro`、按钮 `cta`、流程图标签、五条原则 `principles`。

### 新增一篇研究文章
在 `content.py` 的 `POSTS` 列表里**最前面**加一项（列表顺序就是网站上的显示顺序，最新的放最前）：

```python
{
    "slug": "my-new-post",          # 网址：/research/my-new-post/，只用小写英文和连字符
    "date": "2027-01",              # 机器可读日期
    "en": {"date": "January 2027", "title": "...", "summary": "一两句摘要", "body": """<p>正文 HTML</p>"""},
    "zh": {"date": "2027 年 1 月",  "title": "...", "summary": "...",        "body": """<p>正文 HTML</p>"""},
},
```

正文用简单 HTML：`<p>`、`<h2>`、`<ul>/<ol>/<li>`、`<b>`、`<em>`、`<a href>`。**中英文两份都要写**，否则会报错。

### 改联系邮箱
`content.py` 顶部 `SITE["email"]`，另外 `PAGES["join"]` 正文里也写了一次，用全局搜索一起替换。

### 改样式
`assets/style.css`。颜色变量在最上面的 `:root`：白底、深蓝文字、亮蓝点缀。英文标题和首页介绍使用 Space Mono，英文正文使用 DM Sans，中文使用 Noto Sans SC。字体本地存放在 `assets/fonts/`，许可证同目录。

首页第一屏只显示介绍，`assets/home.js` 控制逐字展现和滚动后工厂内容的淡入。开启系统“减少动态效果”时直接显示内容。

## 4. 生成预览包（可选）

```bash
python3 build.py --relative /tmp/cirint-preview
```

会输出一份所有链接都是相对路径的版本，可以直接双击打开、拖到任意静态托管上或发给别人看，不影响正式网站。

## 5. 上线和基础设施

| 项目 | 现状 | 在哪里管 |
|---|---|---|
| 代码仓库 | `pingwang365/cirint-site`，`main` 分支 | GitHub |
| 托管 | GitHub Pages，从 `main` 分支根目录发布，已开启 Enforce HTTPS | 仓库 Settings → Pages |
| 域名 / DNS | 域名在 Cloudflare。`@` 有 4 条 A 记录指向 `185.199.108.153` / `.109.153` / `.110.153` / `.111.153`；`www` 是 CNAME 指向 `pingwang365.github.io` | Cloudflare → cirint.com → DNS |
| 邮箱 | `admin@cirint.com` 用 Cloudflare Email Routing 转发到负责人的私人邮箱（只能收，不能直接发） | Cloudflare → cirint.com → Email → Email Routing |

注意事项：

- **DNS 的 5 条记录保持灰色云朵（DNS only）。** 如果改成橙色（代理），GitHub 续签 HTTPS 证书可能失败；真要开代理，Cloudflare 的 SSL 模式必须设为 Full。
- **Email Routing 自动加的 MX 和 TXT 记录不要删**，删了 admin@ 就收不到信。
- 要新增转发地址（比如 jobs@），在 Email Routing → Routing rules 里加，每个域名最多 200 条。
- GitHub Pages 设置、Cloudflare 账号目前由负责人管理，需要改动请找负责人。

## 6. 内容原则（重要）

公司有一份内部的《Circuit Intelligence 图解说明书》（工厂理念、工段、设备、自我迭代规则等）。**那是内部理念，不是对外内容。** 网站上的文章是参照 [pi.website](https://www.pi.website/) 的风格，从那份理念里提炼、重写出来的。继续写的时候请遵守：

1. **讲思想，不讲内部操作。** 不出现内部文件夹名、命令行、脚本名、版本号、内部工具代号。
2. **不编造成绩。** 没发生的事不写成已经发生；里程碑（第 1 / 5 / 10 / 20 款）只能写成“目标”，有了实测数据再更新。不写虚构的客户、投资方、团队履历。
3. **语气像研究笔记**：简短、具体、自信，不用营销腔。标题短，摘要一两句话。
4. **中英文同时更新**，两边意思一致，中文不要写成翻译腔。
5. 拿不准能不能公开的内容，先问负责人。

## 7. 用 AI 改网站

仓库里有 `CLAUDE.md`，Claude Code 等 AI 工具打开仓库时会自动读取，里面写了上面的规则。直接对它说“加一篇关于 XX 的文章”“把首页标题改成……”即可，改完让它运行 `python3 build.py` 并在本地预览确认后再推送。
