from playwright.sync_api import sync_playwright
import time

# 目标网站（必须展示，满足作业要求）
TARGET_URL = "https://quotes.toscrape.com/"

print("=" * 50)
print("🤖 智能浏览代理启动成功！")
print(f"🌐 目标网站：{TARGET_URL}")
print("=" * 50)

def run_bot():
    with sync_playwright() as p:
        # 启动浏览器（headless=False 表示你能看到浏览器窗口）
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        # 访问目标网站
        page.goto(TARGET_URL)
        print("✅ 成功打开网站！")
        time.sleep(2)  # 等待页面加载

        all_quotes = []
        current_page = 1

        while True:
            print(f"\n----- 📄 正在抓取第 {current_page} 页数据 -----")
            # 提取当前页面所有名言
            quote_elements = page.locator(".quote")
            quotes = quote_elements.all_text_contents()

            for quote in quotes:
                all_quotes.append(quote)
                print(quote)
                print("-" * 40)

            # 检查是否有下一页按钮
            next_button = page.locator("li.next > a")
            if next_button.count() > 0:
                print("🔜 检测到下一页，正在跳转...")
                next_button.click()
                time.sleep(1.5)  # 等待下一页加载
                current_page += 1
            else:
                print("\n🏁 没有下一页了，抓取完成！")
                break

        # 保存结果到文件
        with open("名言收集结果.txt", "w", encoding="utf-8") as f:
            f.write(f"📚 网站地址：{TARGET_URL}\n\n")
            f.write("\n\n".join(all_quotes))

        print(f"\n🎉 总共抓取了 {len(all_quotes)} 条名言！")
        print("💾 结果已保存到「名言收集结果.txt」文件中！")
        browser.close()

if __name__ == "__main__":
    run_bot()