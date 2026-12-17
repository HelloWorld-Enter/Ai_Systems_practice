def hours_to_minutes(hours):
    minutes = float(hours)*60
    return minutes

def favourite_book(bookname):
    print(f"你最喜欢的书是{bookname.title()}")

def main():
    book = input("请输入你最喜欢的书名")
    favourite_book(book)
    hours = input("需要转换的小时数：")
    print(f"{hours_to_minutes(hours)}")
    
if __name__ == "__main__":
    main()