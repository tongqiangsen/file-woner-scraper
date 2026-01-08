import urllib.request
import urllib.parse
import re
import csv
import datetime
import os

class BasicScraper:
    """使用Python标准库的简单网页抓取工具，无需安装额外依赖"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def scrape_website(self, url):
        """从指定URL抓取内容"""
        try:
            print(f"正在抓取网站: {url}")
            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req) as response:
                html = response.read().decode('utf-8')
                print("网页内容抓取成功！")
                return html
        except Exception as e:
            print(f"抓取网站时出错: {e}")
            return None
    
    def extract_content(self, html, keyword):
        """从HTML中提取包含关键词的内容"""
        if not html:
            return []
        
        print(f"正在查找关键词: {keyword}")
        # 简单的正则表达式匹配，查找包含关键词的段落
        pattern = r'<p[^>]*>([^<]*' + re.escape(keyword) + r'[^<]*)</p>'
        matches = re.findall(pattern, html, re.IGNORECASE)
        
        results = []
        for match in matches:
            results.append({
                'content': match.strip(),
                'keyword': keyword
            })
        
        print(f"找到 {len(results)} 个包含关键词 '{keyword}' 的内容")
        return results
    
    def save_to_csv(self, results, filename=None):
        """将结果保存到CSV文件"""
        if not results:
            print("没有找到符合条件的内容")
            return None
        
        if not filename:
            today = datetime.datetime.now().strftime("%Y%m%d")
            filename = f"scraped_content_{today}.csv"
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['content', 'keyword']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for result in results:
                    writer.writerow(result)
            
            print(f"已将 {len(results)} 条内容保存到 {filename}")
            return filename
        except Exception as e:
            print(f"保存文件时出错: {e}")
            return None

# 使用示例
if __name__ == "__main__":
    try:
        print("=" * 50)
        print("网页内容抓取工具 (仅使用Python标准库)")
        print("=" * 50)
        
        scraper = BasicScraper()
        
        # 抓取百度首页
        url = "https://www.baidu.com"
        html = scraper.scrape_website(url)
        
        if html:
            # 定义关键词列表
            keywords = ['百度', '搜索', '新闻']
            
            all_results = []
            for keyword in keywords:
                results = scraper.extract_content(html, keyword)
                all_results.extend(results)
            
            # 保存结果
            if all_results:
                output_file = scraper.save_to_csv(all_results)
                if output_file:
                    print("\n抓取完成！")
                    print(f"结果已保存到文件: {output_file}")
            else:
                print("\n未找到任何匹配关键词的内容")
        
        print("\n程序执行完毕")
    
    except Exception as e:
        print(f"程序运行出错: {e}")