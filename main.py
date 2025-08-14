"""
Основная функция для первичной конфигурации.

"""
# -*- coding: utf-8 -*-


import csv  # модуль для работы с CSV‑файлами
import os  # функции ОС: пути, каталоги
from netmiko import (Netmiko, NetmikoBaseException, NetmikoAuthenticationException)
from paramiko.ssh_exception import SSHException


def main():
    headers = ['device_type', 'host', 'username', 'password', 'secret','timeout']


if __name__ == '__main__':
    main()  # точка входа при запуске скрипта напрямую
    
    
    
    