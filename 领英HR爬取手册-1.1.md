# 领英HR爬取手册 1.1

## 标准化流程
0. 拿到目标公司领英链接，形如https://www.linkedin.com/company/union-ai/
1. 打开公司主页，若失败终止流程
2. 检查关注状态：若未关注，点击关注按钮；若点击关注按钮后有弹窗，处理弹窗（点击"以后再说"）
3. 导航到员工页面，有两个方案：
   - 方案1：直接点击"员工"标签页，形如
        若有“更多”，点击“更多”
   - 方案2：打开公司的people页面，形如https://www.linkedin.com/company/union-ai/people/
        若有“下一页”，点击“下一页”
4. 阅读页面中的员工信息，看看哪些是可获取的（显示真名而非“领英会员”，并且有“关注”或者“发消息”按钮）
5. 判断是否符合HR人员：人资>部门负责人>高管>普通人（注意准备一些英文的岗位title示例），按照条件选择0~3人，选满3人后则停止。
6. 循环执行下属步骤9~12，直到条件7满足3人。
7. 阅读与判断，记录符合条件的人的个人页面链接和职位title
8. 对于对方的个人页面链接，需要点进去看看是否能访问，并非404或者无权查看或者只是一个搜索界面
9. 如果对方的个人界面是一个搜索词条，会搜索出n个结果，则根据title和公司名称，判断哪个是我们要找的，并点进去那个人的个人资料。
10. 获得对方个人资料的url就是他的领英个人页面链接形如https://www.linkedin.com/in/ishanshrivastava/
11. 获得0~3个潜在hr的链接与title，记录在项目根目录companyinfo.md文件里，格式要求如下：
12. 把过程中阅读到的资料，对方公司的基本情况和动态等信息，存入company_profiles文件夹下面，命名为“公司名+company+info.md”文件里



## 完整版流程(在实际执行中，陆续把最有效的函数和参数步骤填入下面)
0. 拿到目标公司领英链接，形如https://www.linkedin.com/company/union-ai/
- 来源1 ：用户提供
- 来源2：用户指定位于根目录的文件companylist.txt中的第几行
  函数：view_files
  参数：{
    "files": [{"file_path": "f:\\sys\\o\\OneDrive - LightGroup\\programs\\2_bytools\\trae\\pa-linkedin\\companylist.txt", "start_line_one_indexed": 行号, "end_line_one_indexed": 行号}],
    "explanation": "获取指定行的公司链接"
  }
- 来源3：用户指定遍历companylist.txt文件里的某些链接或者所有链接，对于每个公司链接都执行一遍下述步骤

1. 打开公司主页，若失败说明链接错误，终止流程
函数：mcp_streamable-mcp-server_chrome_navigate
参数：{
  "url": "https://www.linkedin.com/company/listen-labs/",
  "height": 720,
  "width": 1280
}

验证页面加载：
函数：mcp_streamable-mcp-server_chrome_get_web_content
参数：{
  "textContent": true
}

2. 检查关注状态：若未关注，点击关注按钮；若点击关注按钮后有弹窗，处理弹窗（点击"以后再说"）
2.1 检查关注状态，获取页面交互元素：
函数：mcp_streamable-mcp-server_chrome_get_interactive_elements
参数：{
  "includeCoordinates": true
}
2.2 判断是否已关注：
- 在公司领英页面查找"关注"按钮，如果有"关注"按钮，说明未关注
- 如果显示"已关注"或没有关注按钮，说明已关注
2.3 若未关注，点击关注按钮：
函数：mcp_streamable-mcp-server_chrome_click_element
参数：{
  "selector": "body > div:nth-of-type(6) > div:nth-of-type(3) > div > div:nth-of-type(2) > div > div:nth-of-type(2) > main > div:nth-of-type(1) > section > div > div:nth-of-type(2) > div:nth-of-type(2) > div > div:nth-of-type(3) > div > div:nth-of-type(1) > div:nth-of-type(1) > button:nth-of-type(1)",
  "waitForNavigation": false
}
2.4 处理可能的弹窗：
函数：mcp_streamable-mcp-server_chrome_get_interactive_elements
参数：{
  "includeCoordinates": true
}
如果出现弹窗，点击"以后再说"按钮：
函数：mcp_streamable-mcp-server_chrome_click_element
参数：{
  "selector": "以后再说按钮的选择器",
  "waitForNavigation": false
}
3. 导航到员工页面，有两个方案：
   - 方案1：直接点击"员工"标签页
        函数：mcp_streamable-mcp-server_chrome_get_interactive_elements
        参数：{
          "includeCoordinates": true
        }
        函数：mcp_streamable-mcp-server_chrome_click_element
        参数：{
          "selector": "#ember155",
          "waitForNavigation": false
        }
        若有"更多"，点击"更多"
   - 方案2：打开公司的people页面
        函数：mcp_streamable-mcp-server_chrome_navigate
        参数：{
          "url": "https://www.linkedin.com/company/listen-labs/people/",
          "height": 720,
          "width": 1280
        }
        若有"下一页"，点击"下一页"

4. 阅读页面中的员工信息，看看哪些是可获取的（显示真名而非"领英会员"，并且有"关注"或者"发消息"或者"加为好友"按钮）
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": true
   }
   
   获取页面交互元素：
   函数：mcp_streamable-mcp-server_chrome_get_interactive_elements
   参数：{
     "includeCoordinates": true
   }
   
   如果页面内容不足，滚动页面查看更多：
   函数：mcp_streamable-mcp-server_chrome_keyboard
   参数：{
     "keys": "PageDown"
   }
   
   注意：此步骤仅查看员工集合页面整体情况，不进入个人主页，个人主页访问将在步骤7-9处理。
   
5. 判断是否符合HR人员：人资>部门负责人>高管>普通人（注意准备一些英文的岗位title示例），按照条件选择0~3人，选满3人后则停止。
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": true
   }
   
   函数：mcp_streamable-mcp-server_chrome_get_interactive_elements
   参数：{
     "includeCoordinates": true
   }
   
   分析员工信息，识别HR相关职位：
   - Human Resources Manager/Director
   - Talent Acquisition Manager/Specialist
   - Recruiter
   - People Operations Manager
   - HR Business Partner
   - 其他类似职位
   
   根据职位优先级排序：人资>部门负责人>高管>普通人
   记录符合条件的员工信息（姓名、职位、是否有"关注"或"发消息"按钮）

6. 循环执行下属步骤7~10，直到找到满足条件的3人。
7. 阅读与判断，记录符合条件的人的个人页面链接和职位title
   获取员工集合页面的交互元素：
   函数：mcp_streamable-mcp-server_chrome_get_interactive_elements
   参数：{
     "includeCoordinates": true
   }
   
   对于符合条件的员工，点击其姓名链接（在新标签页中打开）：
   函数：mcp_streamable-mcp-server_chrome_click_element
   参数：{
     "selector": "符合条件的员工姓名链接选择器",
     "waitForNavigation": false
   }
   
   获取新打开的员工个人资料页面内容：
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": true
   }
   
   判断是否为个人资料页面：
   - 检查页面URL是否形如：https://www.linkedin.com/in/用户名/
   - 检查页面内容是否包含个人资料信息（如个人简介、工作经历等）
   
   如果确认为个人资料页面，保存该链接和职位title：
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": false,
     "htmlContent": true
   }
   
   获取当前页面URL：
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": true
   }
 
8. 对于对方的个人页面链接，需要点进去看看是否能访问，并非404或者无权查看或者只是一个搜索界面
   验证页面是否可访问：
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": true
   }
   
   检查页面内容：
   - 如果是404错误或无权查看，记录为不可访问
   - 如果是搜索界面，进入步骤9处理
   - 如果是正常的个人资料页面，记录链接和职位title
 
9. 如果对方的个人界面是一个搜索词条，会搜索出n个结果，则根据title和公司名称，判断哪个是我们要找的，并点进去那个人的个人资料。
判断搜索结果页面中的链接是否为个人资料链接：
   - 检查链接URL是否形如：https://www.linkedin.com/in/用户名/
   - 点击符合条件的搜索结果
   函数：mcp_streamable-mcp-server_chrome_click_element
   参数：{
     "selector": "符合条件的搜索结果链接选择器",
     "waitForNavigation": false
   }
   
   验证点击后的页面是否为个人资料页面：
   函数：mcp_streamable-mcp-server_chrome_get_web_content
   参数：{
     "textContent": true
   }
   
   备用方案：如果直接点击失效，使用title+公司名+姓名的方式搜索
   函数：mcp_streamable-mcp-server_chrome_navigate
   参数：{
     "url": "https://www.linkedin.com/search/results/people/?keywords=员工姓名",
     "height": 720,
     "width": 1280
   }
   
   函数：mcp_streamable-mcp-server_chrome_get_web_content
    参数：{
      "textContent": true
    }
10. 获得对方个人资料的url就是他的领英个人页面链接形如https://www.linkedin.com/in/ishanshrivastava/
11. 获得0~3个潜在hr的链接与title，记录在项目根目录companyinfo.md文件里，格式要求如下：

11.1 将前面步骤中确认并保存的个人资料链接（形如https://www.linkedin.com/in/用户名/）和对应的职位title整理

11.2 读取现有的companyinfo.md文件内容：
函数：view_files
参数：{
  "files": [{"file_path": "f:\\sys\\o\\OneDrive - LightGroup\\programs\\2_bytools\\trae\\pa-linkedin\\companyinfo.md", "read_entire_file": true}],
  "explanation": "读取现有的companyinfo.md文件内容"
}

11.3 将新找到的公司信息填入文件底部，格式为"# 公司名"，然后换行输出各个潜在hr的title与链接。例如：
'''
...（上面是之前的记录）
# Mem0
CEO - Mem0 (Memory for AI Agents) https://www.linkedin.com/in/taranjeet7114/
Co-Founder & CTO, Mem0 (YC S24) https://www.linkedin.com/in/deshrajdry/
Founder https://www.linkedin.com/in/ishanshrivastava/
Member of Technical Staff @ Mem0 | CS @ USC https://www.linkedin.com/in/prateekchhikara/
AI Engineer @mem0ai (YC 24) https://www.linkedin.com/in/parshva-daftari/
'''

11.4 如果在该公司的领英链接里找到0个或者前面找不到people界面，则输出"not found"
'''
# Mem0
not found
'''

11.5 更新companyinfo.md文件：
函数：write_to_file
参数：{
  "file_path": "f:\\sys\\o\\OneDrive - LightGroup\\programs\\2_bytools\\trae\\pa-linkedin\\companyinfo.md",
  "rewrite": true,
  "content": "文件原有内容加上新添加的公司信息"
}
12. 把过程中阅读到的资料，对方公司的基本情况和动态等信息，存入company_profiles文件夹下面，命名为"公司名+company+info.md"文件里

