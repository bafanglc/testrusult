import re
from typing import List, Dict, Union

def reg_search(text: str, regex_list: List[Dict[str, str]]) -> List[Dict[str, Union[str, List[str]]]]:
    results = []
    for pattern_dict in regex_list:
        result_dict = {}
        for field, pattern in pattern_dict.items():
            if field == '换股期限':
                date_pattern = r'(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日.*?(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日'
                match = re.search(date_pattern, text, re.DOTALL)
                if match:
                    y1, m1, d1, y2, m2, d2 = match.groups()
                    date1 = f"{y1}-{int(m1):02d}-{int(d1):02d}"
                    date2 = f"{y2}-{int(m2):02d}-{int(d2):02d}"
                    result_dict[field] = [date1, date2]
                else:
                    result_dict[field] = None
            else:
                try:
                    compiled = re.compile(pattern)
                    match = compiled.search(text)
                    if match:
                        groups = match.groups()
                        if groups:
                            result_dict[field] = groups[0] if len(groups) == 1 else list(groups)
                        else:
                            result_dict[field] = match.group(0)
                    else:
                        result_dict[field] = None
                except re.error as e:
                    print(f"正则错误: {pattern}, {e}")
                    result_dict[field] = None
        results.append(result_dict)
    return results


if __name__ == "__main__":
    text = '''
    标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份
    有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债
    券。
    换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束
    之日满 12 个月后的第一个交易日起至可交换债券到期日止，即 2023 年 6 月 2
    日至 2027 年 6 月 1 日止。
    '''
    regex_list = [
        {
            '标的证券': r'(\d{6}\.SH)',
            '换股期限': 'custom'
        }
    ]

    result = reg_search(text, regex_list)
    print(result)