#include <iostream>
#include <iomanip>
using namespace std;

int main(){

    // Input the function of a(s), s^4 + 10s^3 + 35s^2 + 50s + 24
    // double as[] = {1, 10, 35, 50, 24}; 
    double as[] = {1, 3, 3, 1}; 


    int row = sizeof(as) / sizeof(double);
    int col = row / 2 + row % 2;

    double Rough_Table[row][col]; // Rough table declaration

    for(int i = 0; i < 2 * col; i++){ // Initialization of the rough table
        if(i < row){
            Rough_Table[i % 2][i / 2] = as[i];
        }
        else{
            Rough_Table[i % 2][i / 2] = 0;
        }

    }

    for(int i = 2 ; i < row; i++){ // Calculate all the remaining value of the rough table
        for(int j = 0; j < col; j++){
            if(j == col - 1){ // Last column
                Rough_Table[row][col] = 0;
            }
            else{
                Rough_Table[i][j] = 
                Rough_Table[i - 2][0] * Rough_Table[i - 1][j + 1] - Rough_Table[i - 2][j + 1] * Rough_Table[i - 1][0];
                if(Rough_Table[i - 1][0] != 0){ // Avoid the zero divisor
                    Rough_Table[i][j] /= -Rough_Table[i - 1][0];
                }
            }
        }
    }

    // Print the rough table
    cout << "Rough table: " << endl;
    for(int i = 0; i < row; i++){

        cout << "s^"<< row - i - 1 << " | ";
        for(int j = 0; j < col; j++){
            cout << " ";
            if(Rough_Table[i][j] < 1e-10 && Rough_Table[i][j] > -1e-10){ // Print zero more clearly
                cout << 0;
            }
            else{
                cout << setprecision(4) <<  Rough_Table[i][j];
            }
            cout << " ";
        }

        cout << endl;
    }

    for(int i = 0; i < row; i++){ // Check if the system is stable
        if(Rough_Table[i][0] < 0 || abs(Rough_Table[i][0]) < 1e-5){
            cout << "Unstable Polynomial" << endl;
            return 0;
        }
    }
    cout << "Stable Polynomial" << endl;

}