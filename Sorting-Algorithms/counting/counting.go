package counting

func Sort(A []int) {
	n := len(A)

	k := A[0]
	for i := range n {
		if A[i] < 0 {
			A = nil
			return
		}
		k = max(k, A[i])
	}
	k++

	B := make([]int, n)
	C := make([]int, k)

	// We want to make C a slice that contains the numeber of an element in the A
	for i := range n {
		C[A[i]]++
	}

	// C[i] is going to show the number of the elements more than or equal to i
	for j := 1; j < k; j++ {
		C[j] += C[j-1]
	}

	// C[i] is going to show the first element of 'i's
	for j := k - 1; j > 0; j-- {
		C[j] = C[j-1]
	}
	C[0] = 0

	for i := range n {
		B[C[A[i]]] = A[i]
		C[A[i]]++
	}
	for i := range n {
		A[i] = B[i]
	}
}
