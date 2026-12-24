# 知乎搜索 API 与问题去重 · Search Zhihu and group answers by question

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=readme_zh&capability=zhihu.posts.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=readme_en&capability=zhihu.posts.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=readme_en)

Group results by the public question URL. 将同一问题下的回答合并，统计该页每个问题对应多少条结果。只使用知乎公开问题链接，忽略其他域名。

[中文接口说明](https://onefeedapi.com/zh/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api) · [API reference](https://onefeedapi.com/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api)

## 本地运行 · Offline demo

Python 3.9+ · No key or installation required. All demo records are synthetic.

```sh
python3 report.py
python3 -m unittest
```

<details><summary>示例输出 · Sample output</summary>

```json
{
  "source": "demo",
  "items_received": 3,
  "report": [
    {
      "question": "https://www.zhihu.com/question/123",
      "results": 2
    }
  ],
  "has_more": false,
  "billing": null
}
```
</details>

Use `python3 report.py --input private/page.json` to analyze a saved OneFeedAPI page locally. Keep customer data outside version control. Missing values remain unknown.

## 实时查询 · One paid page

`GET /v1/zhihu/posts/search` · `zhihu.posts.search`

```json
{
  "query": "家用储能"
}
```

Install the [Python SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Check [current pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api) first. Replace the example input with a public search term.

```sh
python3 -m pip install onefeedapi==0.1.0
python3 report.py --live "家用储能" --max-price 0.002
```

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。失败请求不扣费，成功返回空列表可能计费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Successful empty pages may use credits. Failed requests are free. Check the receipt before running again. Never share credentials or raw customer records in issues.

**[知乎问题归并](https://onefeedapi.com/zh/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=field_note)**

同一个问题可能出现多条回答。记录“命中回答数”和“独立问题数”，避免把五个回答统计为五个选题。

Report unique questions separately from the number of matching answers.
