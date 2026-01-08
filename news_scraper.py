import requests
from bs4 import BeautifulSoup
import csv
import datetime
import os
import traceback  # 添加traceback模块用于详细错误信息

class NewsScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.results = []
    
    def scrape_website(self, url):
        """从指定URL抓取内容"""
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()  # 检查请求是否成功
            soup = BeautifulSoup(response.text, 'html.parser')
            return soup
        except Exception as e:
            print(f"抓取网站 {url} 时出错: {e}")
            return None
    
    def extract_articles(self, soup, article_tag, title_tag, content_tag, url_tag=None, date_tag=None):
        """从BeautifulSoup对象中提取文章内容"""
        if not soup:
            return []
        
        articles = []
        for article in soup.select(article_tag):
            try:
                title_element = article.select_one(title_tag)
                content_element = article.select_one(content_tag)
                
                if title_element and content_element:
                    title = title_element.get_text().strip()
                    content = content_element.get_text().strip()
                    
                    article_data = {
                        'title': title,
                        'content': content
                    }
                    
                    # 提取URL（如果有）
                    if url_tag and article.select_one(url_tag):
                        if article.select_one(url_tag).has_attr('href'):
                            article_data['url'] = article.select_one(url_tag)['href']
                    
                    # 提取日期（如果有）
                    if date_tag and article.select_one(date_tag):
                        article_data['date'] = article.select_one(date_tag).get_text().strip()
                    
                    articles.append(article_data)
            except Exception as e:
                print(f"提取文章时出错: {e}")
        
        return articles
    
    def filter_by_keywords(self, articles, keywords):
        """根据关键词筛选文章"""
        filtered_articles = []
        for article in articles:
            for keyword in keywords:
                if (keyword.lower() in article['title'].lower() or 
                    keyword.lower() in article['content'].lower()):
                    article['matched_keyword'] = keyword
                    filtered_articles.append(article)
                    break
        
        return filtered_articles
    
    def save_to_csv(self, articles, filename=None):
        """将筛选后的文章保存到CSV文件"""
        if not articles:
            print("没有找到符合条件的文章")
            return
        
        if not filename:
            today = datetime.datetime.now().strftime("%Y%m%d")
            filename = f"news_articles_{today}.csv"
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
                fieldnames = ['title', 'content', 'url', 'date', 'matched_keyword']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for article in articles:
                    # 确保所有字段都存在
                    article_data = {
                        'title': article.get('title', ''),
                        'content': article.get('content', ''),
                        'url': article.get('url', ''),
                        'date': article.get('date', ''),
                        'matched_keyword': article.get('matched_keyword', '')
                    }
                    writer.writerow(article_data)
            
            print(f"已将 {len(articles)} 篇文章保存到 {filename}")
            return filename
        except Exception as e:
            print(f"保存文件时出错: {e}")
            return None

# 使用示例
if __name__ == "__main__":
    try:
        print("开始运行网页抓取工具...")
        scraper = NewsScraper()
        
        # 示例：抓取百度新闻（更容易测试的网站）
        url = "https://news.baidu.com/"
        print(f"正在抓取网站: {url}")
        soup = scraper.scrape_website(url)
        
        if soup:
            print("网页内容抓取成功，开始提取文章...")
            # 根据百度新闻的HTML结构定义选择器
            articles = scraper.extract_articles(
                soup,
                article_tag='.hotnews li',  # 文章容器的CSS选择器
                title_tag='a',              # 标题的CSS选择器
                content_tag='a',            # 内容摘要的CSS选择器（百度新闻列表页只有标题，所以用同一个选择器）
                url_tag='a',                # URL的CSS选择器
            )
            
            print(f"共抓取到 {len(articles)} 篇文章")
            
            # 定义关键词列表
            keywords = ['疫情', '经济', '科技', '教育']
            print(f"使用关键词进行筛选: {', '.join(keywords)}")
            
            # 根据关键词筛选文章
            filtered_articles = scraper.filter_by_keywords(articles, keywords)
            print(f"筛选后剩余 {len(filtered_articles)} 篇文章")
            
            # 保存筛选后的文章
            output_file = scraper.save_to_csv(filtered_articles)
            if output_file:
                print(f"测试完成！请查看 {output_file} 文件获取结果")
            else:
                print("保存文件失败")
        else:
            print("网页内容抓取失败，请检查网络连接或URL是否正确")
    except Exception as e:
        print(f"运行过程中出现错误: {e}")
        traceback.print_exc()  # 打印详细错误信息