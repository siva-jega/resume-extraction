#include <iostream>
#include <string>
#include <stdio.h>

using namespace std;

int calc(string expr)
{

    size_t operator_positon = 0;
    char op = 0;

    if (expr.find("+") == true)
    {
        operator_positon = expr.find("+");
        op = '+';
    }
    else if (expr.find("-") == true)
    {
        operator_positon = expr.find("-");
        op = '-';
    }
    else if (expr.find("*") == true)
    {

        operator_positon = expr.find("*");
        op = '*';
    }
    else if (expr.find("/") == true)
    {
        operator_positon = expr.find("/");
        op = '/';
    }
    else
    {
        cout << "You didn't pass any opreator" << endl;
    }
    string valu_one = expr.substr(0, operator_positon);
    string valu_two = expr.substr(operator_positon + 1);
    int left = stoi(valu_one);
    int right = stoi(valu_two);
    switch (op)
    {
    case '*':
        cout << left * right << endl;
        break;
    case '/':
        if (right == 0)
        {
            cout << "Math Error" << endl;
        }
        else
        {
            cout << left / right << endl;
        }
        break;
    case '+':
        cout << left + right << endl;
        break;
    case '-':
        cout << left - right << endl;
        break;
    }
    return 0;
}

int main(int argc, char **argv)
{
    string expr = "";
    while (1)
    {
        cout << "Calc (cntl+c to quit)> ";
        cin >> expr;
        calc(expr);
    }
    return 0;
}