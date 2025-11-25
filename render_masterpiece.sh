#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════════
#                         ERGODICITY MASTERPIECE
#              The Hidden Assumption That Shapes Your Reality
# ═══════════════════════════════════════════════════════════════════════════════
#
# Render all chapters of the ergodicity video masterpiece
#
# Usage:
#   ./render_masterpiece.sh preview   - Fast preview (480p)
#   ./render_masterpiece.sh hd        - Production quality (1080p60)
#   ./render_masterpiece.sh 4k        - Highest quality (4K)

QUALITY=${1:-preview}

case $QUALITY in
    preview)
        QUALITY_FLAG="-ql"
        echo "🎬 Rendering at PREVIEW quality (480p15)..."
        ;;
    hd)
        QUALITY_FLAG="-qh"
        echo "🎬 Rendering at HD quality (1080p60)..."
        ;;
    4k)
        QUALITY_FLAG="-qk"
        echo "🎬 Rendering at 4K quality..."
        ;;
    *)
        echo "Unknown quality: $QUALITY"
        echo "Usage: ./render_masterpiece.sh [preview|hd|4k]"
        exit 1
        ;;
esac

echo ""
echo "═══════════════════════════════════════════════════════════════════"
echo "           E R G O D I C I T Y   M A S T E R P I E C E"
echo "       The Hidden Assumption That Shapes Your Reality"
echo "═══════════════════════════════════════════════════════════════════"
echo ""

# All chapters in order
CHAPTERS=(
    "Chapter00_CinematicOpening"
    "Chapter01_TheParadox"
    "Chapter02_TwoAverages"
    "Chapter03_SeeingErgodicity"
    "Chapter04_MathematicalHeart"
    "Chapter05_Implications"
    "ChapterFinale_Revelation"
)

cd /Users/jay/Documents/Manim_opus4.5

for chapter in "${CHAPTERS[@]}"; do
    echo "  🎞️  Rendering: $chapter"
    manim $QUALITY_FLAG ergodicity_masterpiece.py "$chapter" --disable_caching 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "     ✅ Done"
    else
        echo "     ❌ Failed"
    fi
done

echo ""
echo "═══════════════════════════════════════════════════════════════════"
echo "                     RENDERING COMPLETE!"
echo "═══════════════════════════════════════════════════════════════════"
echo ""
echo "📁 Output files in: media/videos/ergodicity_masterpiece/"
echo ""
echo "📋 Video order for final edit:"
echo "   1. Chapter00_CinematicOpening    (~30 sec)"
echo "   2. Chapter01_TheParadox          (~4 min)"
echo "   3. Chapter02_TwoAverages         (~5 min)"
echo "   4. Chapter03_SeeingErgodicity    (~4 min)"
echo "   5. Chapter04_MathematicalHeart   (~5 min)"
echo "   6. Chapter05_Implications        (~3 min)"
echo "   7. ChapterFinale_Revelation      (~2 min)"
echo ""
echo "📝 Total estimated runtime: ~25 minutes"
echo ""
echo "🎵 Suggested music: ambient electronic (Vincent Rubinetti style)"
echo ""
