import requests
from bs4 import BeautifulSoup

def simple_scrape():
    print("开始简单的网页抓取测试...")
    
    # 1. 抓取网页内容
    url = "https://www.baidu.com"
    print(f"正在抓取网站: {url}")
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            print("网页抓取成功！")
            
            # 2. 解析HTML内容
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 3. 提取页面标题
            title = soup.title.string
            print(f"网页标题: {title}")
            
            # 4. 查找所有链接
            links = soup.find_all('a')
            print(f"找到 {len(links)} 个链接")
            
            # 5. 显示前5个链接
            print("\n前5个链接:")
            for i, link in enumerate(links[:5]):
                print(f"{i+1}. {link.get('href', '无链接')} - {link.text.strip() or '无文本'}")
            
            # 6. 关键词搜索示例
            keywords = ["百度", "搜索", "新闻"]
            print(f"\n搜索关键词: {', '.join(keywords)}")
            
            for keyword in keywords:
                elements = soup.find_all(text=lambda text: keyword in text)
                print(f"关键词 '{keyword}' 在页面中出现了 {len(elements)} 次")
            
            print("\n测试完成！")
            return True
        else:
            print(f"抓取失败，状态码: {response.status_code}")
            return False
    
    except Exception as e:
        print(f"发生错误: {e}")
        return False

if __name__ == "__main__":
    simple_scrape()