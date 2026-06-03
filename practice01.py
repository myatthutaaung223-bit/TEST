print("Solution 1")
num = int(input("4桁の数値を入力してください："))
("ValueError: invalid literal for int() with base 10")

a = (num // 1000)
b = (num // 100) % 10
c = (num // 10) % 10
d = (num % 10)
("ValueError: invalid literal for int() with base 10")
total = a + b + c + d

print("各桁の合計は", total, "です。")

print("Solution 2")
#その文字を指定された回数だけ連続して画面に出力するプログラムを記述してください。

text = input("文字を入力してください：")
count = int(input("繰り返したい回数を入力してください："))
result=text*count
print(result)   


print("Solution 3")
#練習問題3：ユーザーに「文字」と「繰り返したい回数（整数）」をそれぞれ入力させ、 
#if 文やループを一切使わずに、その単語を指定された回数だけ「ハイフン（-）」で繋いで 
#画面に出力するプログラムを記述してください。 
#ただし、一番最後にはハイフンが付かないように工夫すること。

text=input("文字を入力してください：")
count =int(input("繰り返したい回数を入力してください："))
result=(text+"-")*count
result=result[-1]
print(result)   
    