import subprocess
import platform
import re


def test_dns_performance(dns_server: str) -> tuple:
    system = platform.system().lower()
    ping_param = "-n" if system == "windows" else "-c"
    timeout_param = "-w" if system == "windows" else "-W"
    encoding = "gbk" if system == "windows" else "utf-8"

    cmd = [
        "ping", ping_param, "5",
        timeout_param, "2000",
        dns_server
    ]

    try:
        result = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            universal_newlines=True, encoding=encoding, errors="ignore"
        )
        output = result.stdout.strip()

        loss_match = re.search(r"(\d+)%.*(丢失|loss)", output)
        packet_loss = float(loss_match.group(1)) if loss_match else -1

        delay_match = re.search(r"(平均|avg).*?(\d+\.?\d*)", output)
        avg_delay = float(delay_match.group(2)) if delay_match else -1

        return (packet_loss, avg_delay)

    except Exception:
        return (-1, -1)


TARGET_DNS = input("请输入要检测的DNS服务器IP地址：")

loss_rate, delay = test_dns_performance(TARGET_DNS)
print(f"检测DNS: {TARGET_DNS}")
if loss_rate == -1 or delay == -1:
    print("检测失败：无法获取丢包率/延迟数据")
else:
    print(f"丢包率：{loss_rate}%")
    print(f"平均延迟：{delay} ms")
