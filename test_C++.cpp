#include <cassert>
#include <iostream>

bool is_even(int num) {
    if (num % 2 == 0) {
        return true;
    } else {
        return false;
    }
}

void test_is_even() {
    assert(is_even(2) == true);   // Покрытие ветви true
    assert(is_even(3) == false);  // Покрытие ветви false
    assert(is_even(0) == true);   // Покрытие граничного случая
    std::cout << "All tests passed." << std::endl;
}

int main() {
    test_is_even();
    return 0;
}
