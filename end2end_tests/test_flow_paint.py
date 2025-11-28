from playwright.sync_api import sync_playwright

def test_single_room_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://127.0.0.1:9200")

        #choose 1 room on first stage
        page.fill('input[name="rooms"]',"1")
        page.click('input[type="submit"]')
        
        # fill one room
        page.fill('input[name="length-0"]', '10')
        page.fill('input[name="width-0"]', '10')
        page.fill('input[name="height-0"]', '10')
        
        # Submit the form
        page.click('input[type="submit"]')
        

        # simple assertion for now
        body_text = page.text_content("body")
        assert "gallons" in body_text.lower()

        browser.close()

if __name__ == "__main__":
    test_single_room_flow()
    print("e2e test is passed")        