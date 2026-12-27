import aiohttp
import asyncio

url = 'https://raw.githubusercontent.com/avito-tech/python-trainee-assignment/main/matrix.txt'

async def get_matrix(url:str) -> List[int]:

    try:

        # Создание сессии.
        async with aiohttp.ClientSession() as session:
            # Установка таймаута для запроса.
            timeout = aiohttp.ClientTimeout(total=10)

            # Отправка запроса.
            async with session.get(url, timeout=timeout) as response:
                response.raise_for_status()

                # Чтение ответа.
                data = await response.text()

                # Чтение матрицы по спирали против часовой стрелки.
                num_list = data.split('|')
                matrix_list = []
                row_list = []
                result = []

                # Очистка матрицы от границ и сохранение чисел в списке.
                for num in num_list:
                    if '+' not in num and '-' not in num:
                        row_list.append(int(num.strip()))
                    else:
                        if row_list != []:
                            matrix_list.append(row_list)
                            row_list = []

                left = 0
                bottom = len(matrix_list) - 1
                right = len(matrix_list) - 1
                top = 0

                while left <= right and top <= bottom:

                    # Обход левой границы.
                    for l in range(left, bottom + 1):
                        result.append(matrix_list[l][left])
                    left += 1
                    # Обход нижней границы.
                    for b in range(left, bottom + 1):
                        result.append(matrix_list[bottom][b])
                    bottom -= 1
                    # Обход правой границы.
                    for r in range(bottom, left - 1, -1):
                        result.append(matrix_list[r][right])
                    right -= 1
                    # Обход верхней границы.
                    for t in range(bottom + 1, left - 1, -1):
                        result.append(matrix_list[top][t])
                    top += 1

                return result

    except aiohttp.ClientResponseError as e:
        raise ConnectionError(f'Ошибка {e.status}') from e
    except asyncio.TimeoutError as e:
        raise TimeoutError('Запрос не успел завершиться вовремя') from e
    except aiohttp.ClientConnectorError as e:
        raise ConnectionError('Ошибка соединения') from e
    except aiohttp.ClientError as e:
        raise ConnectionError('Неизвестная ошибка') from e
    except Exception as e:
        raise RuntimeError('Произошла ошибка') from e

print(asyncio.run(get_matrix(url)))



