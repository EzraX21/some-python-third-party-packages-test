"""Faker + tqdm：生成几条假数据并追加到 documents/outputs/datas.txt。"""

from pathlib import Path

from faker import Faker
from tqdm import trange

OUTPUT = Path(__file__).resolve().parents[1] / "documents" / "outputs" / "datas.txt"

fake = Faker()
datas = []
# 目录不存在时先建出来，否则首次运行会 FileNotFoundError
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT.open("a", encoding="utf-8") as f:
    f.write("name,email,job\n")
    for _ in trange(5):
        data = fake.name() + "," + fake.email() + "," + fake.job() + "\n"
        f.write(data)
