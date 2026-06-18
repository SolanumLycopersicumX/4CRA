# 工具与 API 清单

第一阶段使用 mock tools，第二阶段再接真实 API。

## Mock Tool 优先

| Tool | 输入 | 输出 | 第一阶段用途 |
|---|---|---|---|
| `weather` | city, datetime | rain, temperature, alert, risk | 判断天气风险 |
| `traffic` | origin, destination, datetime | congestion, delay, risk | 判断出行延迟 |
| `calendar` | user_id, date | events, deadlines | 判断日程紧急程度 |
| `holiday` | date, region | holiday/workday/weekend | 判断节假日和调休 |
| `local_event` | city, district, date | events, road closures, crowd risk | 判断本地活动风险 |
| `route` | origin, destination, preference | route options | 生成交通建议 |

## 真实 API 候选

| 类型 | 国内候选 | 国际候选 | 备注 |
|---|---|---|---|
| 天气 | 高德天气、和风天气、心知天气 | Open-Meteo | 优先使用免费或低成本 API |
| 交通/路线 | 高德地图、百度地图、腾讯位置服务 | Google Maps | 国内实习展示优先国内地图生态 |
| 节假日 | Nager.Date 中国配置、自建国务院节假日 JSON | Calendarific | 中国调休建议自建 JSON |
| 新闻/活动 | RSS、本地公众号抓取、公开活动 API | Eventbrite | 第一阶段用 mock，不做爬虫 |
| 日历 | 本地 ICS/JSON | Google Calendar | 先用本地 JSON 模拟 |

## 安全和隐私

1. 不提交 API key。
2. 不保存真实用户位置轨迹。
3. 实验数据优先使用合成数据。
4. 接真实 API 前先写清楚数据来源和调用限制。

