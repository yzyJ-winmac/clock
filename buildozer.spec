[app]

# (str) 应用名称
title = iPhone14Clock

# (str) 包名（小写、无空格）
package.name = clock

# (str) 包域名（iOS/Android打包必需）
package.domain = org.example

# (str) 主程序目录（当前目录）
source.dir = .

# (list) 包含的文件后缀
source.include_exts = py,png,jpg,kv,atlas

# (list) 包含的资源目录（关键：打包数字图片）
source.include_patterns = images/*

# (list) 排除的目录（避免打包虚拟环境）
source.exclude_dirs = venv, .buildozer, bin

# (str) 应用版本
version = 0.1

# (list) 依赖库（仅需kivy）
requirements = python3,kivy

# (list) 支持的屏幕方向（横屏）
orientation = landscape

#
# OSX 配置
#
osx.python_version = 3
osx.kivy_version = 2.3.0  # 使用最新稳定版kivy

#
# Android 配置（保留但不影响iOS打包）
#
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

#
# iOS 核心配置（重点）
#

# kivy-ios 源码地址和分支（适配最新版本）
ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.kivy_ios_branch = master

# ios-deploy 依赖（打包必需）
ios.ios_deploy_url = https://github.com/phonegap/ios-deploy
ios.ios_deploy_branch = 1.10.0

# 禁用代码签名（生成未签名IPA）
ios.codesign.allowed = false

# 跳过签名验证（核心）
ios.no_sign = True

# 包含图片资源（关键：数字图片打包到IPA）
ios.add_assets = images/

# 适配iPhone14横屏分辨率
ios.additional_args = --ios-min-version 14.0 --orientation landscape

#
# Python for iOS 配置
#
ios.python_version = 3.9  # 兼容kivy-ios的稳定版本

[buildozer]

# (int) 日志级别（2=调试模式，方便排查错误）
log_level = 2

# (int) 根用户运行警告（0=关闭，避免权限报错）
warn_on_root = 0

# (str) 构建产物目录
build_dir = ./.buildozer

# (str) 输出目录（IPA会生成到bin目录）
bin_dir = ./bin

# (list) 自定义全局排除项
[app:source.exclude_patterns]
*.pyc
*.pyo
*.swp
.DS_Store