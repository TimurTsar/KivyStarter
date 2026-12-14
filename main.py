from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button

class CalculatorApp(App):

    def AppNumberToDisplay(self, instance): #logic to make a number in display
        self.current_number += instance.text
        self.display.text = self.current_number


    
    def operation(self, instance):
        self.first_number = self.current_number
        self.operate = instance.text
        self.display.text = ''
        self.current_number = ''

    def calculate_result(self, instance):
        self.second_number = self.display.text
        if self.operate == '+':
            self.result = int(self.first_number) + int(self.second_number)
            self.display.text = str(self.result)
            self.current_number = self.result
        elif self.operate == '-':
            self.result = int(self.first_number) - int(self.second_number)
            self.display.text = str(self.result)
            self.current_number = self.result
        elif self.operate == '/':
            try:
                self.result = int(self.first_number) / int(self.second_number)
                self.display.text = str(self.result)
                self.current_number = self.result
            except ZeroDivisionError:
                self.display.text = 'You cannot divide with zero!'
        elif self.operate == '*':
            self.result = int(self.first_number) * int(self.second_number)
            self.display.text = str(self.result)
            self.current_number = self.result


    def reset(self, instance):
        self.display.text = ''
        self.current_number = ''
        self.operate = ''
        self.first_number = ''
        
    def build(self):
        self.current_number = ''
        self.root_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.display = Label(text='0', font_size=48, size_hint=(1, 0.2)) #our display label
        self.layout = GridLayout(cols=3, spacing=10, padding=10)
        self.operation_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.2))

        #making some buttons
        button1 = Button(text='1', font_size=32,background_color=(1, 0, 0, 1))
        button2 = Button(text='2', font_size=32, background_color=(0, 1, 0, 1))
        button3 = Button(text='3', font_size=32, background_color=(0, 0, 1, 1))
        button4 = Button(text='4', font_size=32, background_color=(1, 1, 0, 1))
        button5 = Button(text='5', font_size=32, background_color=(1, 0, 1, 1))
        button6 = Button(text='6', font_size=32, background_color=(0, 1, 1, 1))
        button7 = Button(text='7', font_size=32, background_color=(0.5, 0.5, 0.5, 1))
        button8 = Button(text='8', font_size=32, background_color=(0.5, 0, 0, 1))
        button9 = Button(text='9', font_size=32, background_color=(0, 0.5, 0, 1))
        empty_button = Button(on_press=exit,text='E', font_size=32, background_color=(0, 0, 0, 1))
        button0 = Button(text='0', font_size=32, background_color=(0, 0, 0.5, 1))

        #operation buttons
        button_plus = Button(on_press=self.operation,text='+', font_size=32, background_color=(0.5, 0.5, 0, 1))
        button_minus = Button(on_press=self.operation,text='-', font_size=32, background_color=(0.5, 0, 0.5, 1))
        button_multiply = Button(on_press=self.operation,text='*', font_size=32, background_color=(0, 0.5, 0.5, 1))
        button_divide = Button(on_press=self.operation,text='/', font_size=32, background_color=(0.5, 0.5, 0.5, 1))
        button_equal = Button(on_press=self.calculate_result,text='=', font_size=32, background_color=(0.5, 0.5, 0.5, 1))
        button_clear = Button(on_press=self.reset,text='C', font_size=32, background_color=(0.5,0.5,1,1))

        #binding buttons:
        button0.bind(on_press=self.AppNumberToDisplay)
        button1.bind(on_press=self.AppNumberToDisplay)
        button2.bind(on_press=self.AppNumberToDisplay)
        button3.bind(on_press=self.AppNumberToDisplay)
        button4.bind(on_press=self.AppNumberToDisplay)
        button5.bind(on_press=self.AppNumberToDisplay)
        button6.bind(on_press=self.AppNumberToDisplay)
        button7.bind(on_press=self.AppNumberToDisplay)
        button8.bind(on_press=self.AppNumberToDisplay)
        button9.bind(on_press=self.AppNumberToDisplay)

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

#initiaing application...
if __name__ == '__main__':
    app = CalculatorApp()
    app.run()