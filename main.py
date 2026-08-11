import csv

# 参加者ごとのスコアを集めるための辞書
scores_by_name = {}

# CSVファイルを読み込む
with open("課題2.csv", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["名前"]
        score = int(row["スコア"])

        # 名前が初めて出てきたら空リストを用意する
        if name not in scores_by_name:
            scores_by_name[name] = []

        scores_by_name[name].append(score)

# 参加者ごとに平均点・最高点・最低点を表示し、結果をリストにためる
results = []

for name, scores in scores_by_name.items():
    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)

    print(f"{name}")
    print(f"  平均点: {average:.1f}")
    print(f"  最高点: {highest}")
    print(f"  最低点: {lowest}")

    results.append([name, f"{average:.1f}", highest, lowest])

# 集計結果をCSVファイルに出力する
with open("集計結果.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["名前", "平均点", "最高点", "最低点"])
    writer.writerows(results)
