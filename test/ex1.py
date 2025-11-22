from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# --- PHẦN KHỞI TẠO ---
# Đường dẫn đến chromedriver của bạn
CHROME_DRIVER_PATH = r"E:\chromedriver\chromedriver-win64\chromedriver.exe"
s = Service(CHROME_DRIVER_PATH)
driver = webdriver.Chrome(service=s)
driver.maximize_window() # Mở to cửa sổ trình duyệt

print("Bắt đầu kịch bản kiểm thử Yahoo...")

try:
    # --- BƯỚC 1: VÀO TRANG ---
    driver.get("https://login.yahoo.com/")
    print("Đã mở trang Yahoo Login.")

    # --- BƯỚC 2: ĐỢI 5 GIÂY ---
    # Chờ 5 giây để trang và các quảng cáo (nếu có) tải xong
    # Trong thực tế, chúng ta sẽ dùng WebDriverWait (chờ thông minh)
    time.sleep(5)
    print("Đã chờ 5 giây.")

    # --- BƯỚC 3: TÌM NÚT NEXT ---
    # Đây là phần điền vào chỗ trống
    # Chúng ta tìm bằng ID của nút là "login-signin"
    print("Đang tìm nút 'Next'...")
    next_button = driver.find_element(By.ID, "login-signin")
    print("Đã tìm thấy nút 'Next'.")

    # --- BƯỚC 4: IN RA NỘI DUNG NÚT ĐÓ ---
    # Lấy nội dung của thuộc tính "value" như slide yêu cầu
    button_value = next_button.get_attribute("value")
    print(f"Thuộc tính 'value' của nút Next là: '{button_value}'")

    # (Lưu ý: Để lấy chữ "Next" bạn nhìn thấy, hãy dùng: .text)
    button_text = next_button.text
    print(f"Chữ hiển thị (.text) của nút Next là: '{button_text}'")

    # --- BƯỚC 5: CLICK VÀO NÚT ĐÓ ---
    print("Đang click vào nút 'Next'...")
    next_button.click()

    # --- BƯỚC 6: ĐỢI 3 GIÂY ---
    # Chờ 3 giây để xem trang tiếp theo (trang nhập mật khẩu)
    print("Đã click. Chờ 3 giây...")
    time.sleep(3)

except Exception as e:
    print(f"--- ĐÃ XẢY RA LỖI ---")
    print(e)

finally:
    # --- BƯỚC 7: ĐÓNG TRÌNH DUYỆT ---
    # Dù thành công hay thất bại, cũng luôn đóng trình duyệt
    driver.quit()
    print("Đã đóng trình duyệt. Kịch bản kết thúc.")