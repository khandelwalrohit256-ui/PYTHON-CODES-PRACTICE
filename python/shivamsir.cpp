// #include <iostream>
// using namespace std;
// int main()
// {
//     int a, b, sum;
//     cout << "enter first number: ";
//     cin >>a;
//     cout << "enter second number :";
//     cin >> b;
//     sum = a + b;
//     cout << "sum of two numbers is : " << sum ;
//     return 0;

// }


// #include <iostream>
// using namespace std;

// class Rectangle {
// private:
//     float length, breadth;

// public:
    
//     void getData() {
//         cout << "Enter length: ";
//         cin >> length;
//         cout << "Enter breadth: ";
//         cin >> breadth;
//     }

    
//     float area() {
//         return length * breadth;
//     }
// };

// int main() {
//     Rectangle r;   
//     r.getData();   
//     cout << "Area of Rectangle = " << r.area();
//     return 0;
// }

// #include <iostream>
// using namespace std;

// class Complex {
// private:
//     int real, imag;

// public:
    
//     void getData() {
//         cout << "Enter real part: ";
//         cin >> real;
//         cout << "Enter imaginary part: ";
//         cin >> imag;
//     }

    
//     Complex add(Complex c) {
//         Complex temp;
//         temp.real = real + c.real;
//         temp.imag = imag + c.imag;
//         return temp;
//     }

//     void display() {
//         cout << real << " + " << imag << "i";
//     }
// };

// int main() {
//     Complex c1, c2, c3;

//     cout << "Enter first complex number\n";
//     c1.getData();

//     cout << "Enter second complex number\n";
//     c2.getData();

//     c3 = c1.add(c2);   

//     cout << "Sum of two complex numbers = ";
//     c3.display();

//     return 0;
// }

// #include <iostream>
// using namespace std;
// class Distance {
//     public:
//         int meters;
//         int centimeters;
// };
// int main() {
//     Distance d1, d2, d3;
//     cin >> d1.meters >> d1.centimeters;
//     cin >> d2.meters >> d2.centimeters;
//     d3.meters = d1.meters + d2.meters;
//     d3.centimeters = d1.centimeters + d2.centimeters;
//     if (d3.centimeters >= 100) {
//         d3.meters += d3.centimeters / 100;
//         d3.centimeters %= 100;
//     }
//     cout << d3.meters << "meters "<< d3.centimeters  ;
//     return 0;
// }
    
// #include <iostream>
// using namespace std;

// class Time {
// private:
//     int h, m, s;   

// public:
//     void input() {  
//         cin >> h >> m >> s;
//     }

//     void addTime(Time t1, Time t2) {   
//         s = t1.s + t2.s;
//         m = s / 60;
//         s = s % 60;

//         m = m + t1.m + t2.m;
//         h = m / 60;
//         m = m % 60;

//         h = h + t1.h + t2.h;
//     }

//     void display() {   
//         cout << h << " " << m << " " << s << endl;
//     }
// };

// int main() {
//     Time t1, t2, t3;

//     cout << "Enter first time (HH MM SS): ";
//     t1.input();

//     cout << "Enter second time (HH MM SS): ";
//     t2.input();

//     t3.addTime(t1, t2);

//     cout << "Sum of time (HH MM SS): ";
//     t3.display();

//     return 0;
// }


    


// #include <iostream>
// using namespace std;
// int sum(int a, int b) {
//     return a + b;   
// }

// int main() {
//     int x, y, result;
//     cout << "Enter two numbers: ";
//     cin >> x >> y;
//     result = sum(x, y);   // call by value
//     cout << "Sum = " << result << endl;

//     return 0;
// }

// #include <iostream>
// using namespace std;
// void swapByAddress(int *a, int *b) 
// {
//     int temp = *a;
//     *a = *b;
//     *b = temp;
// }
// void swapByReference(int &a, int &b)
// {
//     int temp = a;
//     a = b;
//     b = temp;
// }
// int main() 
// {
//     int x, y;
//     cout << "Enter two numbers: ";
//     cin >> x >> y;
//     cout << "\nBefore swapping:";
//     cout << "\nx = " << x << " y = " << y << endl;
//     swapByAddress(&x, &y);
//     cout << "\nusing Call by Address:";
//     cout << "\nx = " << x << " y = " << y << endl;
//     swapByReference(x, y);
//     cout << "\nCall by Reference:";
//     cout << "\nx = " << x << " y = " << y << endl;

//     return 0;
// }

// #include <iostream>
// using namespace std;

// inline float square(float x) {
//     return x * x;
// }
// int main() {
//     int a, b;
//     cout << "Enter two numbers: ";
//     cin >> a >> b;

//     cout << "Square of " << a << " = " << square(a) << endl;
//     cout << "Square of " << b << " = " << square(b) << endl;

//     return 0;
// }

// #include <iostream>
// using namespace std;


// void swap(char &x, char &y) {
//     char t = x;
//     x = y;
//     y = t;
// }

// void swap(int &x, int &y) {
//     int t = x;
//     x = y;
//     y = t;
// }

// void swap(float &x, float &y) {
//     float t = x;
//     x = y;
//     y = t;
// }

// int main() {
//     char ch1, ch2;
    
//     cout << "Enter two characters: ";
//     cin >> ch1 >> ch2;

    
//     swap(ch1, ch2);

//     cout << "After swap: " << ch1 << " " << ch2 << endl;

//     return 0;
// }

// #include <iostream>
// #include <string> 
// using namespace std;
// void show(int val) {
//     cout << "Integer value: " << val << endl;
// }
// void show(char val) {
//     cout << "Character value: " << val << endl;
// }
// void show(string val) {
//     cout << "String value: " << val << endl;
// }

// int main() {
//     int myNum = 10;
//     char myChar = 'G';
//     string myText = "Hello Gemini";

    
//     show(myNum);  
//     show(myChar); 
//     show(myText); 

//     return 0;
// }


// #include <iostream>

// using namespace std;
// double area(double radius) {
//     return 3.14 * radius * radius;
// }
// double area(double length, double width) {
//     return length * width;
// }
// double area(double base, double height, char type) {
//     if (type == 't') {
//         return 0.5 * base * height;
//     }
//     return 0;
// }

// int main() {
//     cout << "Circle Area (r=5): " << area(5.0) << endl;
//     cout << "Rectangle Area (5x10): " << area(5.0, 10.0) << endl;
//     cout << "Triangle Area (b=4, h=6): " << area(4.0, 6.0, 't') << endl;

//     return 0;
// }


// #include <iostream>
// using namespace std;
// float calculateBill(float price, int quantity = 1, float discount = 0.0)
// {
//     float total, discountAmount, finalBill;

//     total = price * quantity;
//     discountAmount = (total * discount) / 100;
//     finalBill = total - discountAmount;

//     return finalBill;
// }
// int main()
// {
//     cout << "Bill 1 = " << calculateBill(500) << endl;
//     cout << "Bill 2 = " << calculateBill(500, 2) << endl;
//     cout << "Bill 3 = " << calculateBill(500, 2, 10) << endl;

//     return 0;
// }

// #include<iostream>
// using namespace std;
// int calculateArea(int side)
// {
//     float area;
//     area = side * side;
//     return area;
// }
// int calculateArea(int lenth, int breath)
// {
//     int area;
//     area = lenth*breath;
//     return area;
// }
// float calculateArea(float radius)
// {
//     float area;
//     area = 3.14 * radius * radius;
//     return area;
// }
// int main()

// {
//     int s, l ,b;
//     float r;
//     cout << "Enter side of square (s): ";
//     cin >> s;
//     cout << "Area of Square: " << calculateArea(s) << endl;

//     cout << "---------------------------" << endl;

//     cout << "Enter length and breadth of rectangle (l b): ";
//     cin >> l >> b;
//     cout << "Area of Rectangle: " << calculateArea(l, b) << endl;

//     cout << "---------------------------" << endl;

//     // Circle input
//     cout << "Enter radius of circle (r): ";
//     cin >> r;
//     cout << "Area of Circle: " << calculateArea(r) << endl;

//     return 0;
// }  
// // write a c++ program to count the no. of object created using a constructor

// #include <iostream>
// using namespace std;

// class MyObject {
// private:
    
//     static int count;

// public:
    
//     MyObject() {
//         count++;
//         cout << "Object " << count << " created!" << endl;
//     }

    
//     static void displayCount() {
//         cout << "\nTotal number of objects created: " << count << endl;
//     }
// };
// int MyObject::count = 0;

// int main() {
    
//     MyObject obj1;
//     MyObject obj2;
//     MyObject obj3;

    
//     MyObject::displayCount();

    
//     MyObject obj4;
//     MyObject::displayCount();

//     return 0;
// }




#include<iostream>
using namespace std;
class Box
{
    private:
    static int length;
    static int breath;
    static int height;

    public:
    static void print()
    {
        cout<<"the values of length is :"<< length << endl;
        cout<<"the values of breath is :"<< breath << endl;
        cout<<"the values of height is :"<< height << endl;

    }
};
// initialize
int Box :: length = 10;
int Box :: breath = 20;
int Box :: height = 30;
int main(){
    Box b;
    cout << "static number function is called though object name: \n"<<endl;
    
}