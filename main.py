from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button

class CalculatorApp(App):
    
    def operation(self, instance):
        pass # Placeholder for operation logic
    
    def first_number(self, instance):
        self.empty_number = ''
        

    def second_number(self, instance):
        pass # Placeholder for second number logic

    def reset(self, instance):
        pass # Placeholder for reset logic

        
    def build(self):
        self.root_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.display = Label(text='0', font_size=48, size_hint=(1, 0.2)) #our display label
        self.layout = GridLayout(cols=3, spacing=10, padding=10)
        self.operation_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.2))

        #making some buttons
        button1 = Button(text='1', font_size=32, background_color=(1, 0, 0, 1))
        button2 = Button(text='2', font_size=32, background_color=(0, 1, 0, 1))
        button3 = Button(text='3', font_size=32, background_color=(0, 0, 1, 1))
        button4 = Button(text='4', font_size=32, background_color=(1, 1, 0, 1))
        button5 = Button(text='5', font_size=32, background_color=(1, 0, 1, 1))
        button6 = Button(text='6', font_size=32, background_color=(0, 1, 1, 1))
        button7 = Button(text='7', font_size=32, background_color=(0.5, 0.5, 0.5, 1))
        button8 = Button(text='8', font_size=32, background_color=(0.5, 0, 0, 1))
        button9 = Button(text='9', font_size=32, background_color=(0, 0.5, 0, 1))
        empty_button = Button(text='', font_size=32, background_color=(0, 0, 0, 1))
        button0 = Button(text='0', font_size=32, background_color=(0, 0, 0.5, 1))

        #operation buttons
        button_plus = Button(text='+', font_size=32, background_color=(0.5, 0.5, 0, 1))
        button_minus = Button(text='-', font_size=32, background_color=(0.5, 0, 0.5, 1))
        button_multiply = Button(text='*', font_size=32, background_color=(0, 0.5, 0.5, 1))
        button_divide = Button(text='/', font_size=32, background_color=(0.5, 0.5, 0.5, 1))
        button_equal = Button(text='=', font_size=32, background_color=(0.5, 0.5, 0.5, 1))
        button_clear = Button(text='C', font_size=32, background_color=(0.5,0.5,1,1))

        #adding buttons to the layout
        self.layout.add_widget(button1)
        self.layout.add_widget(button2)
        self.layout.add_widget(button3)
        self.layout.add_widget(button4)
        self.layout.add_widget(button5)
        self.layout.add_widget(button6)
        self.layout.add_widget(button7)
        self.layout.add_widget(button8)
        self.layout.add_widget(button9)
        self.layout.add_widget(empty_button)
        self.layout.add_widget(button0)
        
        #adding operation buttons
        self.operation_layout.add_widget(button_plus)
        self.operation_layout.add_widget(button_minus)
        self.operation_layout.add_widget(button_multiply)
        self.operation_layout.add_widget(button_divide)
        self.operation_layout.add_widget(button_equal)
        self.operation_layout.add_widget(button_clear)

        #adding the display and layouts to the root layout
        self.root_layout.add_widget(self.display)

        self.root_layout.add_widget(self.layout)
        self.root_layout.add_widget(self.operation_layout)

        return self.root_layout

if __name__ == '__main__':
    app = CalculatorApp()
    app.run()