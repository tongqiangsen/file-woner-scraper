# 网络文档自动抓取工具使用指南

## 简介
这是一个简单易用的网络文档自动抓取工具，专为没有编程基础的市场专员设计。它可以帮助你从指定网站自动抓取相关文章和报告，通过关键词筛选获取你需要的信息，大大提高工作效率。

## 使用步骤

### 步骤1：安装必要的Python库
在使用此工具前，你需要安装以下Python库：
```
pip install requests beautifulsoup4
```

### 步骤2：配置抓取参数
打开`news_scraper.py`文件，找到主程序部分（文件底部），修改以下参数：

1. **目标网站URL**：修改`url`变量为你想抓取的网站地址
   ```python
   url = "https://finance.sina.com.cn/"  # 改为你需要的网站
   ```

2. **HTML选择器**：根据目标网站的HTML结构修改选择器
   ```python
   articles = scraper.extract_articles(
       soup,
       article_tag='.news-item',  # 文章容器的CSS选择器
       title_tag='h2',            # 标题的CSS选择器
       content_tag='p',           # 内容摘要的CSS选择器
       url_tag='a',               # URL的CSS选择器
       date_tag='.date'           # 日期的CSS选择器
   )
   ```

3. **关键词列表**：修改`keywords`变量为你感兴趣的关键词
   ```python
   keywords = ['经济', '市场', '股票', '投资']  # 改为你需要的关键词
   ```

### 步骤3：运行脚本获取结果
1. 打开命令提示符（按Win+R，输入cmd，回车）
2. 导航到脚本所在目录
   ```
   cd 你的脚本目录路径
   ```
3. 运行脚本
   ```
   python news_scraper.py
   ```
4. 查看结果：脚本会在当前目录生成一个CSV文件，包含所有匹配关键词的文章

## 常见问题解答

### 如何确定正确的CSS选择器？
1. 在Chrome浏览器中打开目标网站
2. 右键点击你想抓取的元素（如文章标题）
3. 选择"检查"
4. 在开发者工具中查看该元素的HTML结构
5. 找出能唯一标识该元素的CSS选择器

### 如何抓取多个网站？
你可以创建一个网站列表，然后循环遍历：
```python
websites = [
    {
        "url": "https://finance.sina.com.cn/",
        "article_tag": ".news-item",
        "title_tag": "h2",
        "content_tag": "p",
        "url_tag": "a",
        "date_tag": ".date"
    },
    {
        "url": "https://另一个网站/",
        "article_tag": "另一个选择器",
        # ...其他选择器
    }
]

for site in websites:
    soup = scraper.scrape_website(site["url"])
    articles = scraper.extract_articles(
        soup,
        article_tag=site["article_tag"],
        title_tag=site["title_tag"],
        content_tag=site["content_tag"],
        url_tag=site["url_tag"],
        date_tag=site["date_tag"]
    )
    # 筛选和保存...
```

### 如何定期自动运行？
你可以使用Windows的任务计划程序设置定期运行：
1. 打开任务计划程序（按Win+R，输入taskschd.msc，回车）
2. 创建基本任务
3. 设置触发器（如每天早上9点）
4. 设置操作为启动程序，选择python.exe，参数为脚本路径

## 注意事项
- 请遵守网站的使用条款和robots.txt规则
- 不要频繁抓取同一网站，以免被封IP
- 定期检查网站HTML结构变化，及时更新选择器