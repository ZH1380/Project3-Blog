# 罗梓浩的个人博客

Python 程序设计 Project 3：使用 Django 实现的个人博客。

## 功能

- 首页展示个人简介，并按时间倒序列出全部博文；
- 访客无需登录即可阅读首页和文章详情；
- 提供注册页面，注册成功会自动登录；
- 首页头像默认使用占位图，登录后可在“设置头像”页上传自己的头像；
- 登录用户可以发表新文章，作者自动设为当前登录用户；
- 只有文章作者本人可以编辑自己的文章，其他账号访问编辑页会得到 403；
- 使用 Django 自带登录/退出功能；
- 管理后台可以查看、添加和修改博文，并可按作者筛选；
- 使用 SQLite 保存文章和作者关系；
- 数据库已包含初始两条示例博文、一篇通过表单创建并编辑的演示文章，以及演示账号，可直接运行。

## 技术栈

- Python 3.9+
- Django 5.2
- SQLite
- HTML + CSS + Django Template

## 项目结构

```
Blog/
├─ manage.py
├─ requirements.txt
├─ db.sqlite3
├─ Blog/
│  ├─ settings.py
│  └─ urls.py
└─ blogs/
   ├─ models.py          BlogPost 模型、Profile 头像模型
   ├─ forms.py           PostForm、RegisterForm、ProfileForm
   ├─ views.py           首页、详情、注册、头像、新增、编辑
   ├─ urls.py
   ├─ admin.py
   ├─ tests.py
   ├─ management/commands/seed_demo.py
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

在 `Blog/` 目录执行：

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

浏览器打开：

```
http://127.0.0.1:8000/
```

如果 `db.sqlite3` 被删除，可以重新创建演示账号和示例文章：

```bash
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
| `/` | 首页：个人简介、博客文章列表 |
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
- 作者 `luozihao` 登录后可以发表文章，也可以看到并点击“编辑文章”；
- 第二个账号 `test` 登录后可以阅读文章，但访问编辑页会得到 403，文章不会被修改。

## 自动测试

```bash
python manage.py test
```

测试覆盖：

- 首页列出全部文章，并按时间倒序；
- 访客可以阅读首页和详情；
- 未登录访问新增/编辑需要登录；
- 作者可以发表文章，且作者自动为当前用户；
- 作者可以编辑自己的文章，文章数量不增加；
- 其他登录用户尝试编辑会得到 403；
- 只有作者能在详情页看到“编辑文章”按钮；
- 注册成功后自动登录；
- 两次密码不一致时不会创建账号。

## 说明

这是课程 Project 3 的个人博客作业，使用 Django；此前的 Final Project 图文检索网页是另一个项目，使用 FastAPI，二者不要混淆。
