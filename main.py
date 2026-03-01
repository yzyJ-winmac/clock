from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.clock import Clock
from datetime import datetime
from kivy.core.window import Window
import os

# 适配iPhone14横屏尺寸（844x390）
Window.size = (844, 390)

class DigitalClock(App):
    def build(self):
        self.layout = BoxLayout(orientation='horizontal', spacing=20, padding=50)
        # 初始化显示当前时间
        self.update_time(0)
        # 每秒更新时间
        Clock.schedule_interval(self.update_time, 1)
        return self.layout

    def _create_digit_widget(self, num):
        """创建数字Widget，并对图片进行水平翻转"""
        img_path = f'images/{num}.png'
        if os.path.exists(img_path):
            # 创建Image并设置水平翻转
            img = Image(source=img_path, size_hint=(None, None), size=(60, 120))
            img.flip_horizontal = True
            return img
        else:
            # 图片缺失时显示文本数字
            return Label(text=str(num), font_size=80, color=(1,1,1,1))

    def update_time(self, dt):
        # 清空旧的布局内容
        self.layout.clear_widgets()
        # 获取无冒号的时间字符串（如 "123456"）
        current_time = datetime.now().strftime('%H%M%S')
        
        # 遍历每个数字，创建并添加Widget（无冒号）
        for char in current_time:
            digit = int(char)
            digit_widget = self._create_digit_widget(digit)
            self.layout.add_widget(digit_widget)

if __name__ == '__main__':
    DigitalClock().run()