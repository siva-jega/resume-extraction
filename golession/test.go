package main

import "fmt"

func bubblesort(arr []int) {
	var (
		n      = len(arr)
		sorted = false
	)
	for !sorted {
		swapped := false
		for i := 0; i < n-1; i++ {
			if arr[i] > arr[i+1] {
				arr[i+1], arr[i] = arr[i], arr[i+1]
				swapped = true
			}
		}
		if !swapped {
			sorted = true
		}
		n = n - 1
	}
}

func main() {

	arr := []int{99, 1, 23, 41, 25, 66, 2, 10, 41, 28, 73}
	fmt.Println("Ogrinal Value:", arr)
	bubblesort(arr)
	fmt.Println("bubble sort Value:", arr)

}
