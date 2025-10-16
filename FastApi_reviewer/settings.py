# import os
#
# path=os.path.join(os.path.dirname(os.path.realpath(__file__)),'api','models.py')

TORTOISE_ORM = {
    'connections': {
        'default': {
            'engine': 'tortoise.backends.mysql',
            'credentials': {
                'host': '127.0.0.1',
                'port': 3306,  # 建议改为整数
                'user': 'root',
                'password': 'gxy040720',
                'database': 'fastapi_reviewer',
                'minsize': 1,  # 减少资源占用
                'maxsize': 5,  # 根据实际需要调整
                'charset': 'utf8mb4',
                'echo': True,  # 显示执行的 SQL 语句，便于调试
                'ssl': None,  # 如果使用 SSL，可配置
            }
        },
    },
    'apps': {
        'models': {
            'models': [
                # path,
                'FastApi_study.FastApi_reviewer.api.models',  # 👈 完整路径
                #"api.models",
                'aerich.models'
            ],
            'default_connection': 'default'
        }
    },

    'use_tz': False,
    'timezone': 'Asia/Shanghai'
}
