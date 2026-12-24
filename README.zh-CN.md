# 知乎搜索 API 与问题去重

[English](README.en.md) · [OneFeedAPI](README.md)

同一问题可能有多条回答出现在搜索结果中。样例的两条回答都属于问题 123，因此选题清单只有一行，保留命中次数 2。这个数字只反映当前结果页。

## 示例与结果核对

在仓库根目录运行。
```sh
python3 report.py
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "a",
  "url": "https://www.zhihu.com/question/123/answer/456"
}
```
脚本计算结果节选
```json
{
  "question": "https://www.zhihu.com/question/123",
  "results": 2
}
```

## 相关接口与参数

- [知乎内容搜索](https://onefeedapi.com/zh/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=guide_zh&capability=zhihu.posts.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=zhihu-api&utm_content=guide_zh)
