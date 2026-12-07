# #!/bin/bash

# echo "Starting script"

# ls /invalid-directory

# echo "Preparing deployment"

# echo "Deployment completed"


# ဒီနေရာမှာ ls Command မအောင်မြင်ပေမဲ့ Script က ဆက်လက်အလုပ်လုပ်ပါတယ်။ ပိုပြီး အရေးကြီးတာက Final Exit Code ဟာ 0 ဖြစ်နေပါတယ်။ 
# နောက်ဆုံး echo Command အောင်မြင်သွားတဲ့အတွက် ဖြစ်ပါတယ်။
# set -e ဆိုတာ Command Failure ဖြစ်တဲ့အခါ သတ်မှတ်ထားတဲ့ Bash rules အရ Script ကို အလိုအလျောက် ရပ်တန့်ပေးတဲ့ Option ဖြစ်ပါတယ်။

# #!/bin/bash
# set -e

# echo "Starting script"
# ls /invalid-directory
# echo "Preparing deployment"
# echo "Deployment completed"

#!/bin/bash

set -e

check_tool() {
    local TOOL="$1"

    if command -v "$TOOL" >/dev/null 2>&1; then
        echo "AVAILABLE: $TOOL"
        return 0
    else
        echo "NOT AVAILABLE: $TOOL"
        return 1
    fi
}

check_tool terraform
check_tool invalid-tool
check_tool docker

echo "Validation completed"