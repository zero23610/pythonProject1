# 超简化手动安装指南 - 只需3个文件！

## 📁 第1步：创建文件夹
在 C: 盘创建以下文件夹：
```
C:\PowerPointAddins\WebViewer\webapp\
```

## 📝 第2步：创建3个文件

### 文件1: `index.html`
**保存位置**: `C:\PowerPointAddins\WebViewer\webapp\index.html`

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Web Viewer</title>
    <script src="https://appsforoffice.microsoft.com/lib/1/hosted/office.js"></script>
    <style>
        body { font-family: Arial; padding: 20px; background: #f0f0f0; }
        .container { background: white; padding: 20px; border-radius: 10px; }
        input { width: 70%; padding: 10px; margin: 10px 0; }
        button { padding: 10px 20px; background: #4CAF50; color: white; border: none; cursor: pointer; }
        iframe { width: 100%; height: 500px; border: 1px solid #ddd; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🌐 Web Viewer for PowerPoint</h2>
        <input type="url" id="url" placeholder="输入网址，如: https://www.wikipedia.org">
        <button onclick="document.getElementById('frame').src=document.getElementById('url').value">加载</button>
        <br><br>
        快速访问：
        <button onclick="document.getElementById('frame').src='https://www.wikipedia.org'">维基百科</button>
        <button onclick="document.getElementById('frame').src='https://www.khanacademy.org'">可汗学院</button>
        <iframe id="frame" src="about:blank"></iframe>
    </div>
</body>
</html>
```

### 文件2: `manifest.xml`
**保存位置**: `C:\PowerPointAddins\WebViewer\manifest.xml`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<OfficeApp xmlns="http://schemas.microsoft.com/office/appforoffice/1.1" 
           xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" 
           xsi:type="TaskPaneApp">
  <Id>e1d4e6c8-3a5f-4b9d-8c2e-7f9a1b3d5e8c</Id>
  <Version>1.0.0.0</Version>
  <ProviderName>Web Viewer</ProviderName>
  <DefaultLocale>zh-CN</DefaultLocale>
  <DisplayName DefaultValue="Web Viewer"/>
  <Description DefaultValue="网页查看器"/>
  <Hosts><Host Name="Presentation"/></Hosts>
  <DefaultSettings>
    <SourceLocation DefaultValue="http://localhost:8080/webapp/index.html"/>
  </DefaultSettings>
  <Permissions>ReadWriteDocument</Permissions>
</OfficeApp>
```

### 文件3: `start.bat`
**保存位置**: `C:\PowerPointAddins\WebViewer\start.bat`

```batch
@echo off
echo 启动Web Viewer服务器...
cd /d C:\PowerPointAddins\WebViewer
python -m http.server 8080
pause
```

## 🚀 第3步：启动服务器

### 选项A：如果有Python（Windows 10/11自带）
双击运行 `start.bat`

### 选项B：如果没有Python
修改 `start.bat` 内容为：
```batch
@echo off
echo 启动Web Viewer服务器...
cd /d C:\PowerPointAddins\WebViewer
npx http-server -p 8080
pause
```

## ⚙️ 第4步：配置PowerPoint

1. 打开PowerPoint
2. **文件** → **选项** → **信任中心** → **信任中心设置**
3. 选择 **受信任的加载项目录**
4. 添加路径：`C:\PowerPointAddins\WebViewer\`
5. 勾选 **在菜单中显示**
6. 点击 **确定**，关闭所有对话框
7. **完全关闭并重新打开PowerPoint**

## ✅ 第5步：使用加载项

1. 确保服务器在运行（start.bat窗口保持开启）
2. 打开PowerPoint
3. **插入** → **加载项** → **我的加载项**
4. 选择 **共享文件夹** 标签
5. 选择 **Web Viewer**
6. 点击 **添加**

## 🎉 完成！
现在您可以在PowerPoint右侧看到Web Viewer面板了！