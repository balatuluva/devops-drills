#mkdir -p ~/cp1-lab/git-drill && cd ~/cp1-lab/git-drill
#git init -b main
#printf "port=8080\nmode=dev\n" > config.txt
#git add config.txt
#git commit -m "chore: add initial config"
#git switch -c feat/update-mode
#printf "port=8080\nmode=staging\n" > config.txt
#git add config.txt
#git commit -m "feat: switch mode to staging"
#git switch main
#printf "port=9000\nmode=prod\n" > config.txt
#git add config.txt
#git commit -m "fix: update port and mode on main"
#git switch feat/update-mode
#printf "port=8081\nmode=staging\n" > config.txt
#git add config.txt
#git commit -m "feat: adjust port for staging"
#git rebase main
#git add config.txt
#git rebase --continue
#git push -u origin feat/update-mode

