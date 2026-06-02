import requests
import pandas as pd
import time


def search_bonds():
    url = "https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondMarketInfoListEN"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": "https://www.chinamoney.com.cn/english/bdInfo/"
    }

    all_bonds = []
    page_no = 1
    page_size = 15  # 固定每页15条

    while True:
        payload = {
            "pageNo": page_no,
            "pageSize": page_size,
            "isin": "",
            "bondCode": "",
            "issueEntry": "",
            "bondType": "100001",  # Treasury Bond
            "couponType": "",
            "issueYear": "2023",
            "rtngShrt": "",
            "bondSpclPrjctVrty": ""
        }

        try:
            resp = requests.post(url, data=payload, headers=headers, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            result_list = data.get("data", {}).get("resultList", [])

            if not result_list:
                print(f"第{page_no}页无数据，抓取完成")
                break

            print(f"第{page_no}页,获取{len(result_list)}条")

            for bond in result_list:
                record = {
                    "ISIN": bond.get("isin", ""),
                    "Bond Code": bond.get("bondCode", ""),
                    "Issuer": bond.get("entyFullName", ""),
                    "Bond Type": bond.get("bondType", ""),
                    "Issue Date": bond.get("issueStartDate", ""),
                    "Latest Rating": bond.get("debtRtng", "")
                }

                if record["Bond Type"] == "Treasury Bond" and "2023" in record["Issue Date"]:
                    all_bonds.append(record)

            page_no += 1
            time.sleep(0.5)

        except Exception as e:
            print(f"请求出错: {e}")
            break

    print(f"总计获取{len(all_bonds)}条数据")
    return all_bonds


if __name__ == "__main__":
    bonds = search_bonds()
    if bonds:
        df = pd.DataFrame(bonds)
        df = df[["ISIN", "Bond Code", "Issuer", "Bond Type", "Issue Date", "Latest Rating"]]
        df.to_csv("data.csv", index=False, encoding="utf-8-sig")
        print("数据已保存到 data.csv")
        print("前5条预览:")
        print(df.head())
    else:
        print("未获取到数据")