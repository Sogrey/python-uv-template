import requests

def main():
    print("请求示例网站...")
    response = requests.get("https://api.github.com")
    print(f"状态码: {response.status_code}")
    print("项目运行成功！")

if __name__ == "__main__":
    main()