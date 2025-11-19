#!/bin/bash

set -e

# prev_rx=0
# prev_tx=0
# first_run=1

while true; do
    ram=$(free -m | awk '/Mem:/ { printf "%.1fG/%.1fG", $3/1024, $2/1024}')

    # read -r rx tx < <(
    #     awk 'NR > 1 { print $2, $10 }' /proc/net/dev |
    #     awk '{ sum_rx+=$1; sum_tx+=$2 } END { print sum_rx,sum_tx }'
    # )
    #
    # if [ "$first_run" -eq 1 ]; then
    #     prev_rx=$rx
    #     prev_tx=$tx
    #     first_run=0
    #     sleep 1
    #     continue
    # fi
    #
    # rx_speed=$(( (rx - prev_rx) * 8 / 1024 / 1024))
    # tx_speed=$(( (tx - prev_tx) * 8 / 1024 / 1024))
    #
    # prev_rx=$rx
    # prev_tx=$tx

    wifi_info=""
    if command -v iwconfig &> /dev/null; then
        wifi_name=$(iwconfig 2> /dev/null | awk '/ESSID:/ { print $4 }' | cut -d '"' -f2)
        wifi_speed=$(iwconfig 2> /dev/null | awk '/Bit Rate/ { print $2" "$3 }' | cut -d '=' -f2)
        wifi_info="${wifi_name} ${wifi_speed}"
    else
        wifi_info="N/A"
    fi

    battery_status=""
    bat_path=/sys/class/power_supply/BAT0
    if [ -d $bat_path ]; then
        capacity=$(cat $bat_path/capacity)
        status=$(cat $bat_path/status)

        battery_icon=""
        if [ "$status" = "Charging" ]; then
            battery_icon="^"
        else
            battery_icon="v"
        fi

        battery_status="${battery_icon} ${capacity}"
    else
        battery_status="No battery"
    fi

    datetime=$(date +'%Y-%m-%d %H:%M:%S')

    echo "mem: ${ram} | wifi: ${wifi_info} | ${battery_status} | ${datetime}"
    sleep 1
done
