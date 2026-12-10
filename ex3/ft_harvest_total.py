# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: doallard <doallard@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/10 19:18:15 by doallard          #+#    #+#              #
#    Updated: 2026/12/10 19:21:40 by doallard         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_harvest_total():
    Day_1 = input("Day 1 harvest: ")
    Day_2 = input("Day 2 harvest: ")
    Day_3 = input("Day 3 harvest: ")
    Total = int(Day_1) + int(Day_2) + int(Day_3)
    print(f"Total harvest: {Total}")

ft_harvest_total()
    