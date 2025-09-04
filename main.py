import time
import re

from config import ACCOUNT_ID
from pin_job import get_latest_job
from color import GREEN, RESET, RED, BLUE
from follow_api import follow, get_user_id
from api_golike import complete_job, skip_job
from like_job import like


def main():
    cookie = input("Nhập cookie: ")
    n = int(input("Nhập số lần muốn chạy: "))

    total_price = 0
    success_count = 0

    for i in range(1, n + 1):
        print(f"\n=== Lần {i}/{n} ===")

        # Lấy job mới
        job_data = get_latest_job()
        if not job_data:
            print("[-] Không có job để thực hiện, chờ 5 giây...")
            time.sleep(5)
            continue

        # Lấy username từ link Pinterest
        match = re.findall(
            r"https?://(?:www\.)?pinterest\.com/([^/]+)/?", job_data["link"]
        )
        if match:
            username = match[0]
            user_id = get_user_id(cookie, username)
            print("Username:", username)
        else:
            print(f"{RED}[!] Không tìm thấy username trong link{RESET}")
            skip_job(job_data)
            continue

        # Thực hiện follow
        print("[*] Đợi 7 giây trước khi follow/like..", end="", flush=True)
        for j in range(7):
            print(".", end="", flush=True)
            time.sleep(1)
        print()
        if "/pin/" in job_data["link"]:
            success = like(cookie, job_data)
        else:
            success = follow(user_id, cookie, username)
        if success:
            if complete_job(job_data):
                total_price += job_data.get("price_after_cost", 0)
                success_count += 1
                print(f"{BLUE}[+] Total price: {total_price}{RESET}")
            else:
                print(f"{RED}[!] complete_job thất bại, gửi report...{RESET}")
                skip_job(job_data)
        else:
            print(f"{RED}[!] Job bị lỗi!{RESET}")
            skip_job(job_data)

        print(
            f"{GREEN}[+] Hoàn tất {success_count} job thành công / {i} lần chạy{RESET}"
        )

        # Delay trước khi chạy job tiếp theo
        print("[*] Đợi 10 giây trước khi job tiếp theo...", end="", flush=True)
        for j in range(10):
            print(".", end="", flush=True)
            time.sleep(1)
        print(" ✅")


if __name__ == "__main__":
    main()
