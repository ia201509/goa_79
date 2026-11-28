def remove_duplication(arr: list[int]) -> list[int]:
    new = []
    for num in arr:
        if arr.count(num) == 1:
            new.append(num)

    return new