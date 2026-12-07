import os
import shutil
import time
from playwright.sync_api import sync_playwright

profile_dir = "C:\\Users\\pc\\.gemini\\antigravity\\scratch\\social-autoposter\\browser_profile"
temp_profile = "C:\\Users\\pc\\AppData\\Local\\hermes\\cache\\scratch\\browser_profile_copy"

if os.path.exists(temp_profile):
    shutil.rmtree(temp_profile, ignore_errors=True)
print("Copying browser profile safely...")
try:
    shutil.copytree(profile_dir, temp_profile, ignore=shutil.ignore_patterns("Singleton*", "Cookies*", "Sessions*", "*.lock"), dirs_exist_ok=True)
except Exception as e:
    print(f"Copy warning (ignored): {e}")
media_path = "C:/Users/pc/AppData/Local/hermes/cache/scratch/test_story.png"
bio_link = "https://soundwave-5y5z.onrender.com/"
caption = "ye story sallu ne nhi mene lgaayi hai ye testing phase hai"

with sync_playwright() as p:
    print("Launching persistent browser context from copy...")
    context = p.chromium.launch_persistent_context(
        user_data_dir=temp_profile,
        headless=False,
        args=["--start-maximized"]
    )
    
    page = context.new_page()
    
    # 1. Update Instagram Bio Link
    print("Navigating to Instagram Edit Profile...")
    try:
        page.goto("https://www.instagram.com/accounts/edit/", timeout=60000)
        time.sleep(5)
        
        # Try to find website input field
        bio_input = page.locator("input[name='biography'], textarea[name='biography'], input#biography").first
        if bio_input.is_visible():
            print("Updating bio...")
            bio_input.fill(bio_link)
        else:
            # Try website input
            web_input = page.locator("input[name='website']").first
            if web_input.is_visible():
                print("Updating website link...")
                web_input.fill(bio_link)
        
        time.sleep(2)
        # Click submit if available
        submit_btn = page.locator("button:has-text('Submit'), button:has-text('Save')").first
        if submit_btn.is_visible():
            submit_btn.click()
            print("Saved profile updates!")
            time.sleep(3)
    except Exception as e:
        print(f"Bio update note/error: {e}")

    # 2. Post to Instagram
    print("Posting to Instagram feed/story...")
    try:
        page.goto("https://www.instagram.com/", timeout=60000)
        time.sleep(4)
        
        create_btn = page.locator("svg[aria-label='New post'], svg[aria-label='Create']").first
        if create_btn.is_visible():
            create_btn.click()
            time.sleep(2)
            
            with page.expect_file_chooser() as fc_info:
                select_btn = page.locator("button:has-text('Select from computer')").first
                if select_btn.is_visible():
                    select_btn.click()
                else:
                    page.locator("text='Select from computer'").click()
            file_chooser = fc_info.value
            file_chooser.set_files(media_path)
            time.sleep(4)
            
            # Click Next twice
            for _ in range(2):
                next_btn = page.locator("div[role='button']:has-text('Next')").first
                if next_btn.is_visible():
                    next_btn.click()
                    time.sleep(2)
            
            # Add caption
            caption_input = page.locator("div[aria-label='Write a caption...'], div[role='textbox']").first
            if caption_input.is_visible():
                caption_input.fill(caption)
                time.sleep(1)
                
            # Share
            share_btn = page.locator("div[role='button']:has-text('Share')").first
            if share_btn.is_visible():
                share_btn.click()
                print("Successfully shared to Instagram!")
                time.sleep(5)
    except Exception as e:
        print(f"Instagram posting note/error: {e}")

    context.close()
    print("Automation run completed.")
