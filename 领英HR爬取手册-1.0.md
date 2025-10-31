# 领英HR爬取手册

## 手册目的
本手册指导如何系统性地从LinkedIn爬取目标公司的HR相关联系人信息，建立有效的招聘人脉网络。

## 爬取流程

### 第一步：公司搜索与定位
1. 在LinkedIn搜索栏输入目标公司名称
2. 筛选"公司"类别，找到对应公司页面
3. **检查关注状态**：进入公司页面后，首先检查是否已关注该公司
4. **点击关注**：如果未关注，点击"关注"按钮（通常位于公司页面顶部）
5. **处理弹窗**：点击关注后，如果出现问询弹窗，点击"以后再说"
6. 进入公司页面，点击"员工"标签查看所有员工

### 第二步：员工筛选策略
使用LinkedIn的高级搜索功能，按以下优先级筛选：

#### 优先级1：HR专员（最高优先级）
搜索关键词：
- "HR" "Human Resources" "Recruiter" "Talent Acquisition" 
- "招聘" "人力资源" "人才招聘" "HR Specialist" "HR Manager"

#### 优先级2：部门负责人（中等优先级）
搜索关键词：
- "Head of" "Director" "VP" "Vice President" "Manager"
- "部门负责人" "总监" "副总裁" "经理"

#### 优先级3：CEO/CTO/Founder（较低优先级）
搜索关键词：
- "CEO" "CTO" "Founder" "Co-Founder" "Chief Executive Officer"
- "首席执行官" "首席技术官" "创始人" "联合创始人"

#### 优先级4：普通员工（最后选择）
当以上人员都无法联系时，选择相关部门的普通员工

### 第三步：信息收集与验证

#### 基本信息收集
1. 姓名（完整姓名）
2. 职位头衔（完整原文）
3. LinkedIn个人主页链接
4. 地理位置
5. 关注者数量（影响力指标）

#### 背景信息深度挖掘
1. 工作经历（重点关注与招聘相关的经验）
2. 教育背景
3. 技能专长
4. 最近动态（招聘、公司发展等）
5. 共同联系人（评估人脉可达性）

### 第四步：信息整理与输出

## 格式规范（重要规定）

### companyinfo.md格式要求（严格执行）
**格式**：只包含公司名称和职位+链接，**不含其他说明文字**
**结构**：
```
# {公司名称}
{职位原文} {LinkedIn完整链接}
{职位原文} {LinkedIn完整链接}
...
```

**示例**（Mem0公司）：
```
# Mem0 (YC S24)
CEO - Mem0 (Memory for AI Agents) https://www.linkedin.com/in/taranjeet7114/
Co-Founder & CTO, Mem0 (YC S24) https://www.linkedin.com/in/deshrajdry/
Founder https://www.linkedin.com/in/ishanshrivastava/
Member of Technical Staff @ Mem0 | CS @ USC https://www.linkedin.com/search/results/people/?keywords=Prateek%20Chhikara%20Mem0
AI Engineer @mem0ai (YC 24) https://www.linkedin.com/search/results/people/?keywords=Parshva%20Daftari%20Mem0
```

**执行标准**：
- ✅ 只保留公司名称和职位+链接
- ✅ 职位必须使用LinkedIn原文
- ✅ 链接必须是完整URL
- ✅ 每个联系人单独一行
- ✅ 按HR专员>部门负责人>CEO/创始人>普通员工排序
- ❌ **禁止添加**：策略说明、建议顺序、注意事项等额外内容

### 特殊情况处理
**找不到员工界面**：
- 在companyinfo.md中输出：`not found`
- 不添加任何其他内容

**公司链接提供**：
- 用户会提供有效的LinkedIn公司链接
- 格式：`https://www.linkedin.com/company/{company-name}/`

### 1. 公司档案文件（company_profiles文件夹）
**文件名格式**: `{公司名称}_Company_Profile.md`

**内容结构**:
```markdown
# {公司名称}公司详细档案

## 公司基本信息
- 公司名称：
- 业务领域：
- 公司规模：
- 融资情况：
- 技术栈：

## 核心管理层
### {姓名} - {职位}
- LinkedIn：{完整链接}
- 地点：
- 背景经历：
- 招聘状态：
- 联系建议：

## 公司最新动态
- 融资消息：
- 产品发布：
- 招聘状态：

## 联系策略建议
### 优先级排序：
1. {人员1} - {推荐理由}
2. {人员2} - {推荐理由}
...
```

### 2. 推荐联系人文件（companyinfo.md）
**严格执行格式规范**（见上方"格式规范"章节）
**特别注意**：只输出简洁格式，**禁止添加任何额外说明文字**

## 成功案例：Mem0公司爬取

### 执行过程
1. **公司定位**：成功找到Mem0 (YC S24)公司页面
2. **员工搜索**：遍历2页员工列表，识别关键人员
3. **深度挖掘**：获取了CEO、CTO、联合创始人等核心人员的详细信息
4. **策略制定**：基于初创公司特点，制定了合理的联系优先级

### 关键发现
- 公司正在积极招聘（工程、产品、研究岗位）
- 核心团队分布在美印两地
- 技术导向明显，对AI/ML人才需求大
- YC支持背景，团队开放度较高

### 最终输出（符合新格式规范）
**companyinfo.md格式**（简洁版本）：
```
# Mem0 (YC S24)
CEO - Mem0 (Memory for AI Agents) https://www.linkedin.com/in/taranjeet7114/
Co-Founder & CTO, Mem0 (YC S24) https://www.linkedin.com/in/deshrajdry/
Founder https://www.linkedin.com/in/ishanshrivastava/
Member of Technical Staff @ Mem0 | CS @ USC https://www.linkedin.com/search/results/people/?keywords=Prateek%20Chhikara%20Mem0
AI Engineer @mem0ai (YC 24) https://www.linkedin.com/search/results/people/?keywords=Parshva%20Daftari%20Mem0
```

**详细档案**：`company_profiles/Mem0_Company_Profile.md`（包含完整分析）

## 最佳实践建议

### 联系策略优先级
1. **HR专员 > 部门负责人 > CEO/CTO > 普通员工**
2. 初创公司CEO可能更accessible，可适当提高优先级
3. 考虑时区差异，选择合适联系时间

### 人脉可达性评估
1. 检查共同联系人数量
2. 查看对方最近活跃度
3. 评估职位级别与可达性平衡

### 信息质量把控
1. 确保LinkedIn链接准确性
2. 职位头衔保持原文（避免翻译错误）
3. 定期更新信息（建议3个月更新一次）

## 注意事项
- 遵守LinkedIn使用条款，避免过度频繁操作
- 尊重隐私，仅用于合法招聘目的
- 建立长期关系，而非一次性联系
- 准备个性化沟通内容，提高回复率

## 标准化操作流程

### 流程1：直接跳转员工页面法（推荐）
**适用场景**：已知公司LinkedIn URL，快速获取员工信息
**优势**：跳过主页步骤，直接获取员工列表

```javascript
// 步骤1：直接跳转到员工页面
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/{company-name}/people/"})

// 步骤2：获取页面内容，识别关键人员
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤3：如需要更多结果，查找"显示更多"按钮
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "显示更多结果 Show more results"})

// 步骤4：直接搜索具体人员（如已知姓名）
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={姓名}%20{公司名}"})

// 步骤5：获取个人资料链接
// 从搜索结果中提取个人链接，格式：https://www.linkedin.com/in/{username}/
```

### 流程2：传统完整流程法
**适用场景**：需要完整关注流程，建立公司连接
**步骤**：

```javascript
// 步骤1：导航到公司主页
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/{company-name}/"})

// 步骤2：检查关注状态
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "关注 Follow"})

// 步骤3：如未关注，点击关注
mcp_streamable-mcp-server_chrome_click_element({selector: "[data-test-id='follow-button'], .follow-button"})

// 步骤4：处理弹窗（如出现）
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "以后再说 Later"})
mcp_streamable-mcp-server_chrome_click_element({selector: "button[aria-label*='later']"})

// 步骤5：导航到员工页面
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/{company-name}/people/"})

// 步骤6：获取员工信息
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
```

### 流程3：搜索导向法
**适用场景**：无法直接访问员工页面，通过搜索获取信息

```javascript
// 步骤1：搜索公司+职位
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={公司名}%20{职位}"})

// 步骤2：获取搜索结果
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤3：点击具体人员资料
mcp_streamable-mcp-server_chrome_click_element({textQuery: "{人员姓名}"})

// 步骤4：验证个人资料页面
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
```

## 函数调用标准化序列

### 序列A：快速获取员工列表
```javascript
// 函数调用顺序（固定序列）
1. mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/{company-name}/people/"})
2. mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
3. 解析文本内容，提取关键人员信息
4. 如需要更多：mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "显示更多"})
```

### 序列B：获取具体个人资料链接
```javascript
// 已知姓名时的调用序列
1. mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={全名}%20{公司名}"})
2. mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
3. 从结果中提取个人链接（/in/格式）
4. 验证链接：mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/in/{username}/"})
```

### 序列C：处理LinkedIn访问限制
```javascript
// 遇到限制时的处理序列
1. 尝试搜索法：mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={公司名}%20{职位关键词}"})
2. 获取搜索结果：mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
3. 提取可见信息（即使无法访问个人页面）
4. 记录限制情况，使用搜索链接作为替代
```

## MCP操作函数参考

### 标准化函数调用模板

#### 导航类函数
```javascript
// 直接导航（最常用）
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/{company-name}/people/"})

// 搜索导航
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={关键词}"})

// 个人资料导航
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/in/{username}/"})
```

#### 内容获取类函数
```javascript
// 获取页面文本内容
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 获取HTML内容（需要解析结构时）
mcp_streamable-mcp-server_chrome_get_web_content({htmlContent: true})

// 获取特定区域内容
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true, selector: "特定CSS选择器"})
```

#### 交互元素查找类函数
```javascript
// 查找关注按钮
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "关注 Follow"})

// 查找HR相关人员
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "HR Human Resources Recruiter"})

// 查找高管人员
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "CEO CTO Founder Co-Founder"})

// 查找"显示更多"按钮
mcp_streamable-mcp-server_chrome_get_interactive_elements({textQuery: "显示更多结果 Show more results"})
```

#### 点击交互类函数
```javascript
// 点击关注按钮
mcp_streamable-mcp-server_chrome_click_element({selector: "[data-test-id='follow-button']"})

// 点击"以后再说"按钮
mcp_streamable-mcp-server_chrome_click_element({textQuery: "以后再说"})

// 点击具体人员链接
mcp_streamable-mcp-server_chrome_click_element({textQuery: "{人员姓名}"})
```

#### 验证和调试类函数
```javascript
// 截图确认状态
mcp_streamable-mcp-server_chrome_screenshot({storeBase64: true})

// 获取控制台信息
mcp_streamable-mcp-server_chrome_console({maxMessages: 20})

// 注入自定义脚本
mcp_streamable-mcp-server_chrome_inject_script({type: "ISOLATED", jsScript: "自定义JavaScript代码"})
```

### 重要URL模板
```
公司主页: https://www.linkedin.com/company/{company-name}/
员工页面: https://www.linkedin.com/company/{company-name}/people/
个人资料: https://www.linkedin.com/in/{profile-id}/
```

## 最佳实践函数组合

### 组合1：SalesPatriot案例成功模式
**适用场景**：YC初创公司，员工页面可访问，需要获取创始人信息
**成功要点**：直接跳转员工页面 + 搜索导向获取具体链接

```javascript
// 第一步：直接获取员工页面信息
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/salespatriot/people/"})
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
// 结果：获取到Founder、co-founder、Chief of Staff等关键人员信息

// 第二步：通过搜索获取具体个人资料
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords=SalesPatriot%20founder"})
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
// 结果：找到Ben Rhodes-Kropf、Maciej Szymczyk等创始人

// 第三步：验证个人资料链接
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/in/maciej-szymczyk/"})
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
// 结果：确认链接有效，获取详细信息
```

### 组合2：受限访问处理模式
**适用场景**：无法直接访问员工页面或个人资料受限
**策略**：搜索导向 + 使用搜索链接作为替代

```javascript
// 第一步：搜索公司+HR职位
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={公司名}%20HR"})
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 第二步：搜索公司+高管职位
mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={公司名}%20CEO%20CTO%20Founder"})
mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 第三步：记录可用信息，使用搜索链接
// 格式：https://www.linkedin.com/search/results/people/?keywords={姓名}%20{公司名}
```

### 组合3：快速验证模式
**适用场景**：需要快速验证大量个人资料链接有效性

```javascript
// 批量验证个人资料链接
for each profile_link in profile_links:
    mcp_streamable-mcp-server_chrome_navigate({url: profile_link})
    result = mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
    if "404" in result or "页面不存在" in result:
        mark_as_invalid(profile_link)
    else:
        mark_as_valid(profile_link)
```

## 函数使用优先级建议

### 高优先级（首选）
1. `mcp_streamable-mcp-server_chrome_navigate` - 直接跳转，最稳定
2. `mcp_streamable-mcp-server_chrome_get_web_content` - 获取文本内容，最可靠
3. 员工页面URL模板 - `https://www.linkedin.com/company/{name}/people/`

### 中优先级（备选）
1. 搜索URL模板 - `https://www.linkedin.com/search/results/people/?keywords={关键词}`
2. `mcp_streamable-mcp-server_chrome_get_interactive_elements` - 查找特定元素
3. 个人资料URL模板 - `https://www.linkedin.com/in/{username}/`

### 低优先级（最后选择）
1. `mcp_streamable-mcp-server_chrome_click_element` - 点击交互，容易失败
2. `mcp_streamable-mcp-server_chrome_inject_script` - 脚本注入，可能受限
3. `mcp_streamable-mcp-server_chrome_click_element` - 复杂UI交互

## 常见错误处理模式

### 404错误处理
```javascript
// 个人资料不存在时的处理
if response contains "404" or "页面不存在":
    // 回退到搜索链接
    search_url = f"https://www.linkedin.com/search/results/people/?keywords={姓名}%20{公司名}"
    mcp_streamable-mcp-server_chrome_navigate({url: search_url})
```

### 访问限制处理
```javascript
// 个人资料受限时的处理
if response contains "领英会员" or "限制访问":
    // 记录限制状态，使用搜索链接替代
    use_search_link_instead = true
    search_link = f"https://www.linkedin.com/search/results/people/?keywords={姓名}%20{公司名}"
```

### 页面加载失败处理
```javascript
// 页面加载失败时的重试机制
max_retries = 3
for attempt in range(max_retries):
    try:
        mcp_streamable-mcp-server_chrome_navigate({url: target_url})
        result = mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
        if result and len(result) > 100:  # 确保内容有效
            break
    except:
        if attempt == max_retries - 1:
            # 最后一次尝试失败，记录错误
            log_error(f"Failed to load {target_url}")
```

## LinkedIn访问限制说明

### 可见性规则
1. **可查看人员**：只有能看到对方姓名并显示"关注"或"加为好友"按钮的用户才能查看详细信息
2. **限制访问**：名称为"领英会员"的个人资料无法查看详细信息
3. **验证方法**：在录入个人链接前，必须先确认该链接可以正常访问

### 应对策略
1. **优先选择**：优先选择有公开资料的员工
2. **链接验证**：收集链接后，逐个验证链接有效性
3. **替代方案**：对于限制访问的人员，使用搜索链接作为替代
4. **搜索链接格式**：`https://www.linkedin.com/search/results/people/?keywords={姓名}%20{公司名}`

## 特殊情况处理

### 初创公司找不到员工界面
**处理方式**：
1. 在companyinfo.md中输出 `not found`
2. 在详细档案中说明无法获取员工信息
3. 尝试通过其他渠道（官网、招聘网站）获取联系信息

### 公司链接提供方式
**用户会提供有效的LinkedIn公司链接**，格式通常为：
`https://www.linkedin.com/company/{company-name}/`

## 操作流程决策树

### 决策流程图
```
开始爬取新公司的HR信息
        ↓
用户是否提供了公司LinkedIn URL？
        ↓
    是 ← → 否
    ↓       ↓
直接跳转到员工页面    搜索公司名称获取URL
    ↓       ↓
员工页面是否可访问？    获取公司URL
    ↓       ↓
  是 ← → 否      跳转到员工页面
    ↓       ↓           ↓
提取页面人员信息    使用搜索法    员工页面是否可访问？
    ↓       ↓           ↓
是否能找到具体    搜索公司+职位    是 ← → 否
个人资料链接？      ↓           ↓
    ↓       ↓       提取页面人员信息    使用搜索法
  是 ← → 否    是否能找到HR    ↓           ↓
    ↓       ↓       相关人员？    搜索公司+职位
验证个人资料链接    是 ← → 否      ↓           ↓
    ↓       ↓       ↓       记录可用信息    是否能找到HR
链接是否有效？    搜索公司+高管      ↓           ↓
    ↓       ↓       ↓       使用搜索链接    是 ← → 否
  是 ← → 否    记录搜索结果      作为替代       ↓
    ↓       ↓       ↓                    搜索公司+高管
使用直接链接    使用搜索链接    ↓                    ↓
    ↓       ↓       使用搜索链接            记录可用信息
整理输出结果 ← ← ← ← ← ← ← ← ← ← ← ← ←
        ↓
    完成
```

### 快速选择指南

#### 场景1：有公司URL，员工页面可访问
**推荐流程**：直接跳转员工页面法
```javascript
// 最简有效序列
1. mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/company/{name}/people/"})
2. mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
3. 解析结果，提取关键人员
4. 如需具体链接：搜索法补充
```

#### 场景2：有公司URL，员工页面无法访问
**推荐流程**：搜索导向法
```javascript
// 高效替代序列
1. mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={公司名}%20HR"})
2. mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
3. mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/people/?keywords={公司名}%20CEO%20CTO%20Founder"})
4. mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
```

#### 场景3：无公司URL，需先搜索
**推荐流程**：搜索获取URL → 场景1或2
```javascript
// 完整搜索序列
1. mcp_streamable-mcp-server_chrome_navigate({url: "https://www.linkedin.com/search/results/companies/?keywords={公司名}"})
2. mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
3. 提取公司URL，转入场景1或2
```

#### 场景4：需要验证大量个人链接
**推荐流程**：快速验证模式
```javascript
// 批量验证序列
for each link in links:
    mcp_streamable-mcp-server_chrome_navigate({url: link})
    result = mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
    if is_valid_profile(result):
        keep_link(link)
    else:
        replace_with_search_link(link)
```

## 实战案例库

### 案例1：SalesPatriot公司 - 受限访问成功模式

**背景**：LinkedIn员工页面无法直接访问，需要通过搜索法获取信息

**成功函数序列**：
```javascript
// 步骤1：搜索公司创始人信息
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/search/results/people/?keywords=SalesPatriot%20founder"
})

// 步骤2：获取搜索结果
const searchContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤3：解析关键人员信息
// 找到：Maciej Szymczyk - Co-Founder & CEO at SalesPatriot (YC W25)
// 找到：Ben Rhodes-Kropf - Chief Technology Officer at SalesPatriot (YC W25)

// 步骤4：尝试访问具体个人资料（发现404错误）
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/in/maciej-szymczyk/"
})
const profileContent = await mcp_streamable-mpc-server_chrome_get_web_content({textContent: true})
// 结果：页面有效，获取到详细信息

// 步骤5：验证另一个关键人员
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/in/ben-rhodes-kropf/"
})
// 结果：404页面，链接无效
```

**输出结果**：
```
SalesPatriot 关键人员信息：
1. Maciej Szymczyk (有效链接)
   - 职位：Co-Founder & CEO at SalesPatriot (YC W25)
   - 教育：UC Berkeley M.E.T.
   - 荣誉：Forbes 30u30
   - 关注者：4,061位
   
2. Ben Rhodes-Kropf (无效链接)
   - 职位：Chief Technology Officer at SalesPatriot (YC W25)
   - 状态：LinkedIn个人资料链接404
```

**关键经验**：
- 搜索法在员工页面受限时非常有效
- 需要验证每个具体个人链接的有效性
- 优先使用搜索结果中的职位信息，而非依赖具体个人资料链接

### 案例2：Mem0公司 - 标准流程成功模式

**背景**：公司LinkedIn页面可正常访问，使用标准流程

**成功函数序列**：
```javascript
// 步骤1：直接访问公司页面
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/company/mem0/"
})

// 步骤2：跳转到员工页面
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/company/mem0/people/"
})

// 步骤3：获取员工信息
const peopleContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤4：解析关键人员
const keyPeople = parsePeopleFromContent(peopleContent)
```

**输出结果**：
```
Mem0 关键人员信息：
1. 技术联合创始人
2. 产品负责人
3. 运营团队成员
```

### 案例3：ProofofLearn公司 - 混合模式

**背景**：部分页面可访问，需要结合多种方法

**成功函数序列**：
```javascript
// 步骤1：尝试标准流程（部分成功）
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/company/proofoflearn/people/"
})
const partialContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤2：补充搜索法
mcp_streamable-mcp-server_chrome_navigate({
    url: "https://www.linkedin.com/search/results/people/?keywords=ProofofLearn%20founder"
})
const searchContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤3：整合两种来源的信息
const combinedResults = mergeResults(partialContent, searchContent)
```

### 案例4：404错误处理模式

**背景**：多个个人资料链接出现404错误

**处理函数序列**：
```javascript
// 步骤1：批量验证链接有效性
const linksToVerify = [
    "https://www.linkedin.com/in/ben-rhodes-kropf/",
    "https://www.linkedin.com/in/john-doe-example/",
    "https://www.linkedin.com/in/jane-smith-example/"
]

const results = await batchVerifyLinks(linksToVerify)

// 步骤2：为无效链接生成搜索替代
const invalidLinks = results.invalidLinks
const searchAlternatives = invalidLinks.map(link => {
    const name = extractNameFromUrl(link)
    return `https://www.linkedin.com/search/results/people/?keywords=${name}%20{公司名}`
})

// 步骤3：使用搜索替代获取信息
for (const searchUrl of searchAlternatives) {
    mcp_streamable-mcp-server_chrome_navigate({url: searchUrl})
    const searchContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
    // 提取搜索结果中的信息
}
```

## 执行检查清单

### 爬取过程检查
- [ ] 进入公司页面后首先检查关注状态
- [ ] 如未关注，点击"关注"按钮
- [ ] 处理弹窗：点击"以后再说"（如出现）
- [ ] 确认关注成功后再继续后续操作
- [ ] 收集个人链接前，验证链接可访问性
- [ ] 跳过"领英会员"限制访问的个人资料

### 输出前必须检查
- [ ] companyinfo.md只包含公司名称和职位+链接
- [ ] 没有添加任何策略说明或注意事项
- [ ] 职位头衔使用LinkedIn原文
- [ ] 链接完整且有效
- [ ] 按优先级正确排序

### 特殊情况确认
- [ ] 如果找不到员工界面，companyinfo.md输出`not found`
- [ ] 用户提供的公司链接有效且可访问

## 函数调用序列模板库

### 模板1：标准公司HR信息爬取序列
```javascript
// 完整流程模板 - 适用于大多数情况
// 输入：companyName, companyLinkedInUrl（可选）

// 步骤1：获取公司页面
mcp_streamable-mcp-server_chrome_navigate({
    url: companyLinkedInUrl || `https://www.linkedin.com/search/results/companies/?keywords=${companyName}`
})

// 步骤2：获取页面内容
const companyContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 步骤3：尝试访问员工页面
const companyUrl = extractCompanyUrl(companyContent)
if (companyUrl) {
    mcp_streamable-mcp-server_chrome_navigate({
        url: `${companyUrl}/people/`
    })
    const peopleContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
    
    // 步骤4：解析人员信息
    const peopleInfo = parsePeopleInfo(peopleContent)
    return {status: 'success', data: peopleInfo}
} else {
    // 步骤5：使用搜索法
    return await searchBasedApproach(companyName)
}
```

### 模板2：快速搜索验证序列
```javascript
// 快速验证模板 - 适用于需要快速确认的情况
// 输入：personName, companyName, role（可选）

const searchQuery = `${personName} ${companyName} ${role || ''}`.trim()
mcp_streamable-mcp-server_chrome_navigate({
    url: `https://www.linkedin.com/search/results/people/?keywords=${encodeURIComponent(searchQuery)}`
})

const searchContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
const results = parseSearchResults(searchContent)

// 验证结果
if (results.length > 0) {
    const bestMatch = findBestMatch(results, personName, companyName)
    return {status: 'found', data: bestMatch}
} else {
    return {status: 'not_found', data: null}
}
```

### 模板3：批量链接验证序列
```javascript
// 批量验证模板 - 适用于验证大量个人链接
// 输入：linksArray

const validLinks = []
const invalidLinks = []

for (const link of linksArray) {
    try {
        mcp_streamable-mcp-server_chrome_navigate({url: link})
        const content = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
        
        if (isValidProfile(content)) {
            validLinks.push(link)
        } else {
            invalidLinks.push(link)
        }
    } catch (error) {
        invalidLinks.push(link)
    }
}

return {
    status: 'completed',
    validLinks,
    invalidLinks,
    successRate: (validLinks.length / linksArray.length * 100).toFixed(2) + '%'
}
```

### 模板4：受限访问处理序列
```javascript
// 受限访问模板 - 适用于LinkedIn访问受限的情况
// 输入：companyName, targetRoles

const alternativeSources = [
    `https://www.linkedin.com/search/results/people/?keywords=${companyName}%20HR`,
    `https://www.linkedin.com/search/results/people/?keywords=${companyName}%20Recruiter`,
    `https://www.linkedin.com/search/results/people/?keywords=${companyName}%20Founder`,
    `https://www.linkedin.com/search/results/people/?keywords=${companyName}%20CEO`
]

const results = []

for (const sourceUrl of alternativeSources) {
    try {
        mcp_streamable-mcp-server_chrome_navigate({url: sourceUrl})
        const content = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})
        
        const foundPeople = parseSearchResults(content)
        results.push(...foundPeople)
        
        // 如果找到足够结果，提前结束
        if (results.length >= 5) break
    } catch (error) {
        console.log(`Source failed: ${sourceUrl}`)
        continue
    }
}

return {
    status: results.length > 0 ? 'partial_success' : 'failed',
    data: results,
    sourcesUsed: results.length > 0 ? alternativeSources.slice(0, alternativeSources.indexOf(results[results.length-1].source) + 1) : []
}
```

### 模板5：深度信息提取序列
```javascript
// 深度提取模板 - 适用于需要详细信息的情况
// 输入：personProfileUrl

mcp_streamable-mcp-server_chrome_navigate({url: personProfileUrl})
const profileContent = await mcp_streamable-mcp-server_chrome_get_web_content({textContent: true})

// 获取基本信息
const basicInfo = parseBasicProfileInfo(profileContent)

// 获取工作经历
const experienceSection = await extractExperienceSection(profileContent)

// 获取教育背景
const educationSection = await extractEducationSection(profileContent)

// 获取联系方式（如可见）
const contactInfo = await extractContactInfo(profileContent)

return {
    status: 'success',
    data: {
        ...basicInfo,
        experience: experienceSection,
        education: educationSection,
        contact: contactInfo,
        lastUpdated: new Date().toISOString()
    }
}
```

## 工具使用技巧
- 利用LinkedIn高级搜索过滤器
- 善用"人员也查看"功能发现更多联系人
- 关注公司动态，把握最佳联系时机
- 保存搜索条件，定期复查更新

## 关注功能说明
**为什么需要关注公司**：
- 建立与公司的连接关系
- 获取公司最新动态和招聘信息
- 提高后续联系的成功率
- 展示对公司的真实兴趣

**关注按钮位置**：通常位于公司页面顶部，公司Logo和名称附近
**状态判断**：按钮文字会显示"关注"（未关注）或"已关注"（已关注）
**操作建议**：建议每个新公司都点击关注，无论是否立即联系