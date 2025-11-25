#!/bin/bash
# Ergodicity Video - Full Render Script
#
# Usage:
#   ./render_all.sh preview   - Low quality preview (fast)
#   ./render_all.sh hd        - 1080p production quality
#   ./render_all.sh 4k        - 4K highest quality

QUALITY=${1:-preview}

case $QUALITY in
    preview)
        QUALITY_FLAG="-ql"
        echo "Rendering at preview quality (480p15)..."
        ;;
    hd)
        QUALITY_FLAG="-qh"
        echo "Rendering at HD quality (1080p60)..."
        ;;
    4k)
        QUALITY_FLAG="-qk"
        echo "Rendering at 4K quality..."
        ;;
    *)
        echo "Unknown quality: $QUALITY"
        echo "Usage: ./render_all.sh [preview|hd|4k]"
        exit 1
        ;;
esac

echo ""
echo "═══════════════════════════════════════════════════════════════"
echo "  ERGODICITY: The Hidden Assumption That Changes Everything"
echo "═══════════════════════════════════════════════════════════════"
echo ""

# Main scenes
MAIN_SCENES=(
    "Scene01_TheHook"
    "Scene02_TwoAverages"
    "Scene03_ErgodicVsNonErgodic"
    "Scene04_FormalMath"
    "Scene05_CoinFlipExplained"
    "Scene06_DeeperImplications"
    "Scene07_Closing"
    "BonusPhaseSpace"
)

# Premium scenes
PREMIUM_SCENES=(
    "PremiumIntro"
    "BeautifulWealthDynamics"
    "MathematicalBeauty"
    "ElegantConclusion"
    "InteractiveWealth"
    "GasVsWealth"
)

echo "Rendering main scenes..."
echo "------------------------"
for scene in "${MAIN_SCENES[@]}"; do
    echo "  → $scene"
    manim $QUALITY_FLAG ergodicity_video.py "$scene" --disable_caching 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "    ✓ Done"
    else
        echo "    ✗ Failed"
    fi
done

echo ""
echo "Rendering premium scenes..."
echo "---------------------------"
for scene in "${PREMIUM_SCENES[@]}"; do
    echo "  → $scene"
    manim $QUALITY_FLAG premium_scenes.py "$scene" --disable_caching 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "    ✓ Done"
    else
        echo "    ✗ Failed"
    fi
done

echo ""
echo "═══════════════════════════════════════════════════════════════"
echo "  Rendering complete!"
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo "Output files are in: media/videos/"
echo ""
echo "Suggested final video order:"
echo "  1. PremiumIntro"
echo "  2. Scene01_TheHook"
echo "  3. Scene02_TwoAverages"
echo "  4. GasVsWealth OR Scene03_ErgodicVsNonErgodic"
echo "  5. MathematicalBeauty OR Scene04_FormalMath"
echo "  6. Scene05_CoinFlipExplained"
echo "  7. InteractiveWealth"
echo "  8. BeautifulWealthDynamics"
echo "  9. Scene06_DeeperImplications"
echo " 10. ElegantConclusion OR Scene07_Closing"
echo " 11. BonusPhaseSpace (optional)"
echo ""
