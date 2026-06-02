import os
import io
import time
import hashlib
import requests

from PIL import Image
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


def make_driver(headless=False):
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")

    # Selenium Manager will handle the driver for you in modern Selenium.
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(30)
    return driver


def safe_text(text):
    return "_".join(text.strip().lower().split())


def persist_image(folder_path, url, timeout=15):
    try:
        response = requests.get(
            url,
            timeout=timeout,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/142.0.0.0 Safari/537.36"
                )
            },
        )
        response.raise_for_status()
        image_content = response.content
    except Exception as e:
        print(f"ERROR - Could not download {url} - {e}")
        return False

    try:
        image_file = io.BytesIO(image_content)
        image = Image.open(image_file).convert("RGB")
        file_name = hashlib.sha1(image_content).hexdigest()[:10] + ".jpg"
        file_path = os.path.join(folder_path, file_name)

        with open(file_path, "wb") as f:
            image.save(f, "JPEG", quality=85)

        print(f"SUCCESS - saved {file_path}")
        return True
    except Exception as e:
        print(f"ERROR - Could not save {url} - {e}")
        return False


def fetch_image_urls(query, max_links_to_fetch, driver, sleep_between_interactions=1):
    search_url = f"https://www.google.com/search?tbm=isch&q={query}"

    try:
        driver.get(search_url)
    except Exception as e:
        print(f"ERROR - Could not open search page: {e}")
        return set()

    time.sleep(3)

    image_urls = set()
    seen_srcs = set()

    # Try a few times because Google Images loads dynamically
    attempts = 0
    max_attempts = 20

    while len(image_urls) < max_links_to_fetch and attempts < max_attempts:
        attempts += 1

        try:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(sleep_between_interactions)

            # Modern, stable locator style
            thumbnails = driver.find_elements(By.CSS_SELECTOR, "img")

            print(f"Found {len(thumbnails)} images on page")

            for thumb in thumbnails:
                if len(image_urls) >= max_links_to_fetch:
                    break

                src = thumb.get_attribute("src")
                if src and src.startswith("http") and src not in seen_srcs:
                    seen_srcs.add(src)
                    image_urls.add(src)
                    print(f"Collected: {len(image_urls)}")

                # Clicking some thumbnails can reveal larger image URLs.
                try:
                    thumb.click()
                    time.sleep(0.5)
                except Exception:
                    pass

                # Try several possible selectors for the preview image
                preview_candidates = []
                preview_candidates.extend(driver.find_elements(By.CSS_SELECTOR, "img.n3VNCb"))
                preview_candidates.extend(driver.find_elements(By.CSS_SELECTOR, "img.r48jcc"))
                preview_candidates.extend(driver.find_elements(By.CSS_SELECTOR, "img"))

                for img in preview_candidates:
                    if len(image_urls) >= max_links_to_fetch:
                        break
                    preview_src = img.get_attribute("src")
                    if preview_src and preview_src.startswith("http") and preview_src not in seen_srcs:
                        seen_srcs.add(preview_src)
                        image_urls.add(preview_src)
                        print(f"Collected: {len(image_urls)}")

        except Exception as e:
            print(f"WARNING - issue while scraping: {e}")
            time.sleep(1)

    return image_urls


def search_and_download(search_term, number_images=20, target_path="./datasets", headless=False):
    folder_name = safe_text(search_term)
    target_folder = os.path.join(target_path, folder_name)
    os.makedirs(target_folder, exist_ok=True)

    driver = None
    try:
        driver = make_driver(headless=headless)
        urls = fetch_image_urls(
            query=search_term,
            max_links_to_fetch=number_images,
            driver=driver,
            sleep_between_interactions=1,
        )

        print(f"\nTotal image URLs found: {len(urls)}")

        downloaded = 0
        for url in urls:
            if persist_image(target_folder, url):
                downloaded += 1

        print(f"\nDone. Downloaded {downloaded} images into: {target_folder}")

    except Exception as e:
        print(f"FATAL ERROR: {e}")

    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception:
                pass


if __name__ == "__main__":
    search_and_download(
        search_term="Serena Williams",
        number_images=20,
        target_path="./datasets",
        headless=False
    )