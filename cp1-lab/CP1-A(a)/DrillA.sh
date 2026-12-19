#1. Create ~/drill/{logs,app,backup}.
#   mkdir -p ~/drill/{logs,app,backup}
#2. Use a loop to create 50 numbered files in app.
#   for i in {1..50}; do touch ~/drill/app/file_"$i".txt; done (or) touch {1..50}.txt
#3. Find files changed in the last 10 minutes.
#   find ~/drill -type f -mmin -10
#4. Find files over 1 MB under /var (needs sudo).
#   sudo find /var -type f -size +1M 2>/dev/null
#5. Count case-insensitive "error" matches per file under /var/log and show the top 5 files.
#   sudo grep -rci "error" /var/log 2>/dev/null | awk -F: '$2 > 0 {print $2, $1}' | sort -nr | head -n 5
#6. Generate a 500-line mock access log with random IPs, then show the top 10 IPs.
#   for i in {1..500}; do
#   	echo "$((RANDOM%256)).$((RANDOM%256)).$((RANDOM%256)).$((RANDOM%256)) - - [$(date '+%d/%b/%Y:%H:%M:%S %z')] \"GET /page$((RANDOM%10)) HTTP/1.1\" $(shuf -n1 -e 200 200 200 404 500) $((RANDOM%5000)) \"-\" \"Mozilla/5.0\""
#   done > ~/drill/logs/access.log
#   awk '{print $1}' ~/drill/logs/access.log | sort | uniq -c | sort -nr | head -n 10 
#7. Replace a string in place with sed, keeping a backup copy.
#   sed -i.bak 's/old_string/new_string/g' ~/drill/logs/access.log
#8. Create group ops, then chown and chmod 640 a file to it.
#   sudo groupadd -f ops
#   sudo chown "$USER":ops ~/drill/logs/access.log
#   chmod 640 ~/drill/logs/access.log
#9. Create user deploy with no login shell and add it to ops.
#   sudo useradd -r -s /usr/sbin/nologin -G ops deploy
#10. Make a soft link and a hard link, then prove the difference with ls -li.
#    echo "hello link" > ~/drill/app/sample.txt
#    ln -s ~/drill/app/sample.txt ~/drill/app/soft_link.txt
#    ln ~/drill/app/sample.txt ~/drill/app/hard_link.txt
#    ls -li ~/drill/app/sample.txt ~/drill/app/soft_link.txt ~/drill/app/hard_link.txt
#11. Create a .tar.gz of logs and list its contents without extracting.
#    tar -czf ~/drill/backup/logs.tar.gz -C ~/drill logs
#    tar -tzf ~/drill/backup/logs.tar.gz
#12. Show the top 5 largest directories in /usr.
#    sudo du -sh /usr/* 2>/dev/null | sort -hr | head -n 5
#13. Show listening ports and the process that owns each.
#    ss -lntp
#14. Start a background sleep, find its PID, stop it gracefully, then forcefully.
#    sleep 300 &
#    PID=$!
#    ps -pf "$PID"
#    kill -TERM "$PID"
#    sleep 1
#    kill -KILL "$PID" 2>/dev/null || echo "Already exited cleanly"
#15. Check the docker service status, then disable and re-enable it.
#    systemctl status docker --no-pager
#    sudo systemctl disable docker
#    sudo systemctl enable docker
#16. Show the last 20 docker journal lines from the past hour.
#    sudo journalctl -u docker --since "1 hour ago" -n 20 --no-pager
#17. Print only the HTTP status code from curl.
#    curl -s -o /dev/null -w "%{http_code}\n" https://example.com
#18. Look up a domain's A record with dig.
#    dig +short example.com A
#19. Persist an environment variable in ~/.bashrc and reload it.
#    echo 'export DRILL_ENV="staging"' >> ~/.bashrc
#    source ~/.bashrc
#    echo "$DRILL_ENV"
#20. Add a cron job that writes a timestamp every 5 minutes, check that it fires, then remove it.
#    (crontab -l 2>/dev/null; echo "*/5 * * * * date -u '+%Y-%m-%dT%H:%M:%SZ' >> $HOME/drill/logs/cron.log") | crontab -
#    crontab -l
#    grep -i cron /var/log/syslog
#    crontab -l 2>/dev/null | grep -v 'cron\.log' | crontab -
