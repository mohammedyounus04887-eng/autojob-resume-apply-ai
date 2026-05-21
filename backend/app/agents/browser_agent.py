from playwright.sync_api import sync_playwright
import os
import time

def run_browser_apply(job_url: str, resume_path: str, cover_letter: str):
    """Physically opens a browser window and auto-fills a basic application form with Smart Wait."""
    print(f"\n🚀 [PLAYWRIGHT] Launching browser for: {job_url}")
    
    if not os.path.exists(resume_path):
        print(f"❌ Error: Resume file not found at {resume_path}")
        return False

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        try:
            page.goto(job_url, timeout=60000)
            
            # ---------------------------------------------------------
            # THE SMART WAIT UPGRADE
            # ---------------------------------------------------------
            print("\n📝 Waiting for the application form to load...")
            print("👉 IF YOU SEE A LIST OF JOBS: Please manually click on the job title you want!")
            print("⏳ I am pausing and watching the screen. I will wake up as soon as the form appears...")
            
            # This pauses the script for up to 60 seconds until it physically sees a First Name box
            try:
                page.wait_for_selector("input[id*='first'], input[name*='first'], input[placeholder*='First']", timeout=60000)
            except Exception:
                print("❌ Timed out waiting for the form to appear. Did you click a job?")
                return False
                
            time.sleep(2) # Give the page a second to finish animating
            print("✅ Form detected! Auto-filling now...")

            # --- 1. FILL OUT NAME ---
            first_name_input = page.locator("input[id*='first_name'], input[name*='firstName'], input[name*='first_name'], input[placeholder*='First Name']").first
            if first_name_input.count() > 0:
                first_name_input.fill("Vinayak")

            last_name_input = page.locator("input[id*='last_name'], input[name*='lastName'], input[name*='last_name'], input[placeholder*='Last Name']").first
            if last_name_input.count() > 0:
                last_name_input.fill("Bhushetti")

            # --- 2. FILL OUT CONTACT DETAILS ---
            email_input = page.locator("input[type='email'], input[id*='email'], input[name*='email']").first
            if email_input.count() > 0:
                email_input.fill("vinayak.bhushetti.work@gmail.com")

            phone_input = page.locator("input[type='tel'], input[id*='phone'], input[name*='phone']").first
            if phone_input.count() > 0:
                phone_input.fill("+919000000000")

            # --- 3. UPLOAD RESUME ---
            file_input = page.locator("input[type='file'], input[id*='resume'], input[name*='resume']").first
            if file_input.count() > 0:
                file_input.set_input_files(resume_path)
                print("📎 Attached: resume.pdf")
                time.sleep(2)

            # --- 4. PASTE COVER LETTER ---
            cover_input = page.locator("textarea[id*='cover_letter'], textarea[name*='coverLetter'], textarea[placeholder*='Cover Letter']").first
            if cover_input.count() > 0:
                cover_input.fill(cover_letter)
                print("✍️ Pasted tailored cover letter.")

            print("\n🤖 [Playwright] Form auto-filled completely!")
            print("👉 Review the browser window. You can click 'Submit Application' manually to finish.")
            
            time.sleep(30)
            return True

        except Exception as e:
            print(f"\n❌ [CRITICAL ERROR] Playwright crashed: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
        finally:
            browser.close()