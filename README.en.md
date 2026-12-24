# Search Zhihu and group answers by question

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Two answer links in the sample point to question 123. Keep one topic with a hit count of two. This is the number of matches on the current page and says nothing about the question’s lifetime answer count.

## Try the example and check the result

Run from the repository root.
```sh
python3 report.py
```
First record from the [input fixture](sample.json).
```json
{
  "id": "a",
  "url": "https://www.zhihu.com/question/123/answer/456"
}
```
Computed report excerpt
```json
{
  "question": "https://www.zhihu.com/question/123",
  "results": 2
}
```

## Endpoint reference

- [Zhihu content search](https://onefeedapi.com/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=guide_en&capability=zhihu.posts.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=guide_en)
