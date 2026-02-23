# collect_companies.py
from pykrx import stock
import pandas as pd
import json
import os


def get_company_list(sample_only=True):
    # 오늘 날짜 기준 전체 상장기업 조회
    codes = stock.get_market_ticker_list(market="ALL")
    company_list = []
    for code in codes:
        info = stock.get_market_ticker_name(code)
        company_list.append({"code": code, "name": info})
    if sample_only:
        # 20개 샘플만 (코스피/코스닥 골고루)
        return company_list[:20]
    else:
        return company_list


def main():
    os.makedirs('company_codes', exist_ok=True)
    print("전체(2,500개) 수집할까요? (y/n, 샘플만: n)")
    yn = input().strip().lower()
    sample_only = yn != 'y'
    companies = get_company_list(sample_only)
    companies_dict = {}
    for item in companies:
        companies_dict[item["name"]] = {
            "code": item["code"]
            # market/sector 정보는 향후 추가
        }
    outname = "stock_companies_sample.json" if sample_only else "stock_companies.json"
    with open(f"company_codes/{outname}", "w", encoding="utf-8") as f:
        json.dump(companies_dict, f, ensure_ascii=False, indent=2)
    print(f"저장 완료: company_codes/{outname}")


if __name__ == "__main__":
    main()
