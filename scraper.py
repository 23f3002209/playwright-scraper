from playwright.sync_api import sync_playwright

def main():
    total_sum = 0
    
    # Start the Playwright browser session
    with sync_playwright() as p:
        # Launch an invisible Chromium (Chrome) browser
        browser = p.chromium.launch()
        page = browser.new_page()

        # Loop through seeds 1 to 10
        for i in range(1, 11):
            url = f"https://sanand0.github.io/tdsdata/js_table/?seed={i}"
            print(f"Scraping: {url}")
            
            page.goto(url)
            
            # CRITICAL: Wait for the table to actually be rendered by JS
            page.wait_for_selector("table")

            # Find all table data (td) cells and extract their text
            cells = page.locator("td").all_inner_texts()
            
            # Convert text to numbers and add to our total
            for cell in cells:
                try:
                    total_sum += float(cell)
                except ValueError:
                    # If a cell contains text instead of a number, skip it
                    pass 
                    
        browser.close()
        
    # The assignment requires printing the total in the logs
    print(f"FINAL TOTAL SUM: {total_sum}")

if __name__ == "__main__":
    main()
