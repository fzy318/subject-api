import os
import shutil
import subprocess

import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_FILE = os.path.join(BASE_DIR, "HAT", "core", "test_case.py")
RESULT_DIR = os.path.join(BASE_DIR, "allure-results")
REPORT_DIR = os.path.join(BASE_DIR, "allure-report")

pytest_args = [
    "-v",
    "-s",
    "--capture=sys",
    "--clean-alluredir",
    f"--alluredir={RESULT_DIR}",
    TEST_FILE
]

# cd /Users/mac/atm/subject-api
# 切换到虚拟环境命令：source .venv/bin/activate

pytest.main(pytest_args)

# PyCharm 启动时 PATH 可能不含 allure，先通过 which 查找，再回退到安装路径
allure_bin = shutil.which("allure") or "/Users/mac/Downloads/allure-2.29.0/bin/allure"

if not os.path.isfile(allure_bin):
    print("未找到 allure 命令，请安装 allure 并加入 PATH")
else:
    subprocess.call([allure_bin, "generate", "-c", "-o", REPORT_DIR])
    # 启动本地服务并自动在浏览器打开报告（独立进程，避免阻塞脚本）
    subprocess.Popen(
        [allure_bin, "open", REPORT_DIR],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True
    )
    # pip install allure-combine
    # combine-allure("./allure-report")
