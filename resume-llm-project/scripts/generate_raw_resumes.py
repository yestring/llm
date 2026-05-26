import random

names = [
    "张三", "李四", "王五", "赵六",
    "陈明", "刘洋", "杨帆", "黄静",
    "周强", "吴敏", "徐伟", "孙丽",
    "朱芳", "马超", "胡军", "郭娜",
    "林涛", "何静", "罗磊", "高婷",
    "郑浩", "梁雨", "宋阳", "唐雪",
    "许文", "韩梅", "邓超", "萧峰",
    "冯程", "程英", "蔡勇", "彭亮",
    "潘霞", "袁军", "蒋丽", "魏东",
    "傅敏", "沈波", "卢刚", "董辉"
]

schools = [
    "清华大学", "北京大学", "复旦大学", "上海交通大学",
    "浙江大学", "南京大学", "中国科学技术大学", "哈尔滨工业大学",
    "西安交通大学", "同济大学", "武汉大学", "华中科技大学",
    "中山大学", "四川大学", "北京航空航天大学", "南开大学",
    "天津大学", "东南大学", "电子科技大学", "北京师范大学",
    "厦门大学", "华东师范大学", "大连理工大学", "山东大学",
    "中国人民大学", "华南理工大学", "中南大学", "西北工业大学",
    "重庆大学", "吉林大学", "兰州大学", "中国农业大学","苏州大学","南京理工大学"
]

degrees = [
    "本科", "硕士",
    "博士",
    "专科",
    "MBA",
    "博士后",
    "双学位",
    "工程硕士",
    "法学硕士",
    "医学博士"
]

skills = [
    "Python", "Java", "C++", "React", "Vue", "Spring", "SQL",
    "JavaScript", "TypeScript", "Go", "Rust", "Kotlin", "Swift",
    "PHP", "Ruby", "C#", "HTML", "CSS", "Sass", "Less",
    "Angular", "Node.js", "Express", "Django", "Flask", "FastAPI",
    "Docker", "Kubernetes", "Jenkins", "Git", "Linux", "Shell",
    "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch", "Oracle",
    "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy", "Spark",
    "Hadoop", "Kafka", "RabbitMQ", "Redis", "Nginx", "AWS", "Azure",
    "Figma", "Photoshop", "UI设计", "数据分析", "项目管理", "敏捷开发",
    "机器学习", "深度学习", "自然语言处理", "计算机视觉", "数据挖掘"
]

resumes = []

for _ in range(2000):
    name = random.choice(names)
    school = random.choice(schools)
    degree = random.choice(degrees)
    skill = ",".join(random.sample(skills, 3))
    years = random.randint(1,10)
    phone = "13" + str(random.randint(100000000,999999999))

    text = f"{name}，电话{phone}，{school}{degree}，{years}年经验，熟悉{skill}"
    resumes.append(text)

with open(r"C:\Users\93103\PycharmProjects\resume-llm-project\data/raw_resumes.txt","w",encoding="utf8") as f:
    for r in resumes:
        f.write(r+"\n")