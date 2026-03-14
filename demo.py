import random
#các kết quả có thể đạt được 
outcom=[1,2,3,4,5,6]
haha= random.choice(outcom)
print('kết quả của việc tung xúc xắc là :',haha)
# biến cố và các phép toán cơ bản trong biến cố 

omega={1,2,3,4,5,6}
#biến cố A lấy ra được mặt lẻ 
A={1,3,5}
#biến cố B lấy được mặt chấm lớn hơn 4 
B ={5,6}
#phép hợp
print("hợp của 2 biến cố A và B:", A|B)
#phép giao
print('giao của 2 biến cố A và B:', A&B)
#phần bù của A
print('phần bù của biến cố A:',omega-A)
print('phần bù của biến cố B:',omega-B)
# định nghĩa xác suất cổ điển
# P(A)= số lượng phần tử của biến cố A/
        #tổng số phần từ của không gian mẫu
P_A = len(A)/ len(omega)
print("xác suất của biến cố A là :", P_A)
#định nghĩa xác  suất theo thống kê 
#P_-A = k/n (số sỉ)
n=100000
k =0
# thực hiện 
for i in range(1, n+1): # lặp từ 1->n
    if random.choice(outcom)==6:
        k+=1;
    if i%100==0:
        print("lần thứ", i ,'kết quả là 6 xuất hiện'
              ,k, "lần và tuần suất là", k/i, "%")
