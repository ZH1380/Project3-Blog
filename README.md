# 罗梓浩的个人博客

Python 程序设计 Project 3：使用 Django 实现的个人博客。

## 功能

- 首页展示个人介绍，并按时间倒序列出全部文章；
- 访客无需登录即可阅读首页和文章详情；
- 提供注册页面，注册成功后自动登录；
- 登录用户可以发表新文章，作者自动设为当前登录用户；
- 只有文章作者本人可以编辑自己的文章，其他账号访问编辑页会得到 403；
- 使用 Django 自带登录、退出和管理后台；
- 首页默认显示占位头像，登录后可以在设置头像页上传自己的头像；
- 使用 SQLite 保存文章、作者和头像信息；
- 数据库已包含 3 篇演示文章和演示账号，可直接运行。

## 技术栈

- Python 3.10+
- Django 5.2
- SQLite
- HTML + CSS + Django Template

## 项目结构

```
.
├─ manage.py
├─ requirements.txt
├─ db.sqlite3
├─ .gitignore
├─ Blog/
│  ├─ settings.py
│  └─ urls.py
└─ blogs/
   ├─ models.py          BlogPost、Profile
   ├─ forms.py           PostForm、RegisterForm、ProfileForm
   ├─ views.py           首页、详情、注册、头像、新增、编辑
   ├─ urls.py
   ├─ admin.py
   ├─ tests.py
   ├─ management/commands/seed_demo.py
   ├─ static/blogs/default-avatar.png
   ├─ static/blogs/style.css
   └─ templates/
      ├─ 403.html
      ├─ registration/login.html
      ├─ registration/register.html
      └─ blogs/
         ├─ base.html
         ├─ home.html
         ├─ detail.html
         ├─ new_post.html
         ├─ edit_post.html
         └─ profile.html
```

## 运行方式

在仓库根目录执行：

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

浏览器打开：

```
http://127.0.0.1:8000/
```

如果删除了 `db.sqlite3`，可以重新创建演示账号和示例文章：

```bash
python manage.py migrate
python manage.py seed_demo
```

## 演示账号

| 账号 | 密码 | 用途 |
|---|---|---|
| `luozihao` | `admin123456` | 作者、超级管理员，可登录后台 |
| `test` | `test123456` | 第二个普通账号，用来验证“不能编辑作者的文章” |

管理后台：

```
http://127.0.0.1:8000/admin/
```

## 主要页面

| 地址 | 说明 |
|---|---|
| `/` | 首页：个人介绍、文章列表 |
| `/posts/2/` | 文章详情 |
| `/posts/new/` | 写新文章（需要登录） |
| `/posts/2/edit/` | 编辑文章（只有作者本人可以访问） |
| `/accounts/login/` | 登录 |
| `/accounts/register/` | 注册新账号 |
| `/profile/` | 设置头像（需要登录） |
| `/admin/` | Django 管理后台 |

## 权限规则

- 未登录用户访问 `/posts/new/` 或 `/posts/2/edit/` 会跳转到登录页；
- 访客可以打开注册页创建普通账号，注册成功后自动登录；
- 作者 `luozihao` 登录后可以发表文章，也可以看到并点击“编辑这篇文章”；
- 第二个账号 `test` 登录后可以阅读文章，但访问编辑页会得到 403，文章不会被修改。

## 自动测试

在仓库根目录执行：

```bash
python manage.py test
```

当前共有 9 个测试，覆盖首页排序、访客阅读、登录限制、作者发布、作者编辑、其他账号 403、注册成功和密码不一致等情况。

## 仓库内容说明

本仓库只上传 Django 源码、依赖、README 和演示数据库。页面截图和实验报告 PDF 不在仓库中，截图随报告单独提交。

## 说明

这是课程 Project 3 的个人博客作业，使用 Django；此前的 Final Project 图文检索网页是另一个项目，使用 FastAPI，二者不要混淆。
