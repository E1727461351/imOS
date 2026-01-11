

def start_custom_live_server(html_file_path=r"C:\Users\Administrator\Desktop\2.0\data_manage_layer\graph.html", port=5500):
    """
    自定义livereload配置，解决ignore问题
    """
    from livereload import Server
    import webbrowser
    import os

    if not os.path.exists(html_file_path):
        print(f"错误: HTML文件 '{html_file_path}' 不存在")
        return
    
    directory = os.path.dirname(html_file_path)
    html_file = os.path.basename(html_file_path)
    
    # 创建服务器并配置
    server = Server()
    
    # 移除默认的ignore规则
    server.ignore_patterns = []
    
    # 手动添加需要监控的文件模式
    patterns = [
        '*.html', '*.css', '*.js', '*.json', '*.png', '*.jpg', '*.jpeg', '*.gif',
        '*.ico', '*.svg', '*.xml', '*.txt'
    ]
    
    for pattern in patterns:
        server.watch(os.path.join(directory, pattern))
    
    # 特别监控jsons目录
    jsons_dir = os.path.join(directory, 'jsons')
    if os.path.exists(jsons_dir):
        server.watch(os.path.join(jsons_dir, '*.json'))
    
    # 设置根目录
    os.chdir(directory)
    
    url = f"http://127.0.0.1:{port}/{html_file}"
    
    print("=" * 50)
    print(f"🚀 自定义实时服务器已启动!")
    print(f"📍 打开文件: {html_file}")
    print(f"🌐 访问地址: {url}")
    print(f"📁 根目录: {directory}")
    print("🔄 监控所有文件类型")
    print("=" * 50)
    
    webbrowser.open(url)
    
    try:
        server.serve(port=port, host='127.0.0.1', root=directory, open_url_delay=1)
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")

if __name__ == "__main__":
    start_custom_live_server()