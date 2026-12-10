# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plot_area.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: doallard <doallard@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/10 19:10:09 by doallard          #+#    #+#              #
#    Updated: 2026/12/10 19:15:59 by doallard         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plot_area() -> None:
    length = input("Enter length: ")
    width = input("Enter width: ")
    area = int(length) * int(width)
    print(f"Plot area: {area}")


ft_plot_area()