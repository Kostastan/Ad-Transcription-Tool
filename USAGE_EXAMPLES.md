# Usage Examples

## Meta Ads Transcription Tool - Practical Usage Guide

This document provides real-world usage examples and best practices.

## Basic Workflow

### Example 1: Transcribing a Video Ad

**Scenario:** You found an interesting video ad on Facebook and want to analyze the script.

**Steps:**

1. **Find the ad in Meta Ads Library**
   - Visit: https://www.facebook.com/ads/library
   - Search for a brand or topic
   - Click on an ad with a video

2. **Copy the URL**
   - URL will look like: `https://www.facebook.com/ads/library/?id=123456789`
   - Copy the entire URL from browser address bar

3. **Paste into tool**
   - Go to http://localhost:5000
   - Paste URL into input field
   - Click "Transcribe Ad"

4. **Wait for processing**
   - Processing typically takes 1-3 minutes
   - Progress indicator shows status
   - Don't close the page during processing

5. **Review results**
   - Transcription shows full video script
   - Ad copy shows text description
   - Metadata shows run duration, platform, etc.

6. **Copy results**
   - Click "Copy" button next to transcription
   - Click "Copy" button next to ad copy
   - Use copied text for your analysis

### Example 2: Analyzing Multiple Ads

**Scenario:** You want to analyze several competitor ads.

**Best Practice:**

```bash
# Keep tool running
python app.py

# Process each ad one by one
# Copy results to a document/spreadsheet after each transcription
```

**Workflow:**
1. Transcribe first ad → Copy results → Paste to document
2. Transcribe second ad → Copy results → Paste to document
3. Continue for all ads
4. Analyze patterns across all transcriptions

### Example 3: Image-Only Ad

**Scenario:** Ad has no video, only images.

**Expected Behavior:**
- Transcription shows: `[No video found in this ad]`
- Ad copy is still extracted and shown
- Metadata is still available
- This is normal and expected

**Use Case:** Still useful to extract ad copy and metadata for analysis.

## Use Cases

### 1. Competitive Analysis

**Goal:** Understand competitor messaging

**Process:**
1. Search competitor brands in Ads Library
2. Transcribe their video ads
3. Analyze:
   - Key talking points
   - Call-to-action phrases
   - Tone and style
   - Value propositions
   - Pain points addressed

**Example Output Analysis:**
```
Ad 1: Focus on price/savings
Ad 2: Focus on quality/luxury
Ad 3: Focus on convenience/ease
Pattern: Brand emphasizes different benefits per audience
```

### 2. Ad Copy Research

**Goal:** Build a library of effective ad copy

**Process:**
1. Find high-performing ads (indicated by long run times)
2. Extract ad copy and transcriptions
3. Categorize by:
   - Industry
   - Format (video script vs. text)
   - CTA type
   - Opening hooks
   - Closing statements

**Example Collection:**
```
Opening Hooks:
- "Are you tired of..."
- "What if you could..."
- "Imagine never having to..."

CTAs:
- "Get started today"
- "Try it free for 30 days"
- "Join thousands of happy customers"
```

### 3. Market Research

**Goal:** Understand market trends and messaging

**Process:**
1. Search ads by category/industry
2. Transcribe sample of ads
3. Identify trends:
   - Common keywords
   - Emotional appeals
   - Features highlighted
   - Pricing strategies

### 4. Content Creation

**Goal:** Get inspiration for your own content

**Process:**
1. Transcribe successful ads in your niche
2. Note effective phrases and structures
3. Adapt (don't copy) for your own messaging
4. Test different approaches

**Example Inspiration:**
```
Video Structure Pattern:
1. Hook (first 3 seconds): Problem statement
2. Agitation (3-10 seconds): Why problem is painful
3. Solution (10-20 seconds): Introduce product
4. Benefits (20-25 seconds): Show key features
5. CTA (last 5 seconds): Tell viewer what to do

Adapt this structure to your product.
```

### 5. Training and Education

**Goal:** Train team on effective ad messaging

**Process:**
1. Collect transcriptions of successful ads
2. Annotate what makes them effective
3. Use as training materials
4. Reference in creative briefs

## Best Practices

### ✅ Do's

1. **Verify ad is active** before processing (avoid expired ads)
2. **Process one ad at a time** for best results
3. **Copy results immediately** before processing next ad
4. **Keep app running** if processing multiple ads
5. **Use 'base' model** for balance of speed and accuracy
6. **Save transcriptions** to a document/spreadsheet
7. **Note metadata** (run duration, platform) for analysis
8. **Check original ad** if transcription seems off
9. **Use for research and analysis** (not scraping at scale)
10. **Respect copyright** - transcriptions are for analysis only

### ❌ Don'ts

1. **Don't process expired ads** - waste of time
2. **Don't spam requests** - respect Meta's servers
3. **Don't expect perfection** - some errors in transcription are normal
4. **Don't use for copyrighted content** - fair use only
5. **Don't expect instant results** - transcription takes time
6. **Don't close page during processing** - will lose results
7. **Don't transcribe music videos** - speech recognition only
8. **Don't use in production without scaling** - single-user tool
9. **Don't forget to copy results** - not saved automatically
10. **Don't rely solely on automated transcription** - always verify

## Sample Outputs

### Example 1: E-commerce Product Ad

**Input URL:** `https://www.facebook.com/ads/library/?id=XXXXX`

**Transcription:**
```
"Are you tired of wrinkled clothes? Introducing the SteamMaster 3000. 
With just one touch, you can have perfectly pressed garments in seconds. 
No ironing board required. It's portable, powerful, and perfect for travel. 
Over 50,000 satisfied customers. Try it risk-free for 30 days. 
Order now and get 20% off. Click below to get yours today."
```

**Ad Copy:**
```
Say goodbye to wrinkles! 🎉

The SteamMaster 3000 is the fastest way to look sharp without the hassle.

✨ Professional results in seconds
🧳 Perfect for home or travel  
💪 Powerful steam technology
✅ 30-day money-back guarantee

Limited time: 20% OFF + Free Shipping!

Shop Now → [Link]
```

**Metadata:**
- Run Duration: Started running on November 15, 2024
- Platform: Facebook, Instagram
- Page: SteamMaster Official

### Example 2: Software/SaaS Ad

**Input URL:** `https://www.facebook.com/ads/library/?id=YYYYY`

**Transcription:**
```
"Managing a team shouldn't be this hard. That's why we built TaskFlow. 
See every project, deadline, and task in one beautiful dashboard. 
No more endless email threads. No more missed deadlines. 
Join over 10,000 teams getting more done with TaskFlow. 
Start your free trial today. No credit card required."
```

**Ad Copy:**
```
Project management shouldn't feel like another job.

TaskFlow makes teamwork effortless:
• Visual project boards
• Automatic reminders
• Team chat built-in
• Works on any device

Trusted by 10,000+ teams worldwide.

Start Free Trial → No credit card needed!
```

**Metadata:**
- Run Duration: Running for 3 months
- Platform: Facebook, Instagram, Messenger
- Page: TaskFlow Software

## Tips for Different Ad Types

### Video Testimonial Ads
- Transcription captures customer quotes
- Great for understanding what customers value
- Look for emotion words and specific benefits mentioned

### Demo/Tutorial Ads  
- Transcription shows step-by-step process
- Useful for understanding product features
- Note the sequence and emphasis

### Story-Based Ads
- Transcription captures narrative arc
- Analyze the story structure
- Identify emotional peaks and resolution

### Direct Response Ads
- Transcription highlights offer and urgency
- Note the CTA placement and wording
- Track pricing and promotions

## Advanced Usage

### Batch Analysis Workflow

```bash
# Create a spreadsheet with columns:
# URL | Transcription | Ad Copy | Run Duration | Platform | Notes

# For each URL:
1. Process in tool
2. Copy transcription → Paste to column
3. Copy ad copy → Paste to column
4. Copy metadata → Paste to columns
5. Add your own notes → Last column
6. Move to next row

# After collecting 10-20 ads:
- Sort by run duration (longer = more successful)
- Look for patterns in transcriptions
- Identify common phrases and structures
- Note differences between platforms
```

### Competitive Intelligence

```bash
# Monitor competitor ads weekly:
1. Search competitor brand
2. Filter by "Active" ads
3. Transcribe new video ads
4. Compare to previous weeks
5. Track messaging changes

# Track over time:
- New product launches
- Seasonal messaging shifts  
- Promotional patterns
- Target audience changes
```

### Content Inspiration Board

```bash
# Build a swipe file of great ads:
1. Transcribe effective ads
2. Categorize by type:
   - Great hooks
   - Strong CTAs
   - Benefit statements
   - Emotional appeals
3. Review when creating new content
4. Adapt ideas (don't copy) for your brand
```

## Troubleshooting During Use

### "Ad has no video"
- **Cause:** Image-only ad or video not accessible
- **Action:** Still review ad copy and metadata, or try different ad

### Processing is very slow
- **Cause:** Large video or slow internet
- **Action:** Be patient (first time downloads model), or use smaller Whisper model

### Transcription has errors
- **Cause:** Poor audio quality, background noise, accents
- **Action:** Use larger model (small/medium) or verify against video

### Can't find ad URL
- **Cause:** Ad may be restricted to certain regions
- **Action:** Try ads from your country/region

## Conclusion

This tool is most effective when used for:
- ✅ Competitive research
- ✅ Market analysis  
- ✅ Content inspiration
- ✅ Training materials
- ✅ Trend identification

Remember:
- Quality over quantity - analyze fewer ads deeply
- Combine transcription with visual analysis of actual ad
- Use insights ethically and legally
- Respect intellectual property rights
- Focus on learning, not copying

---

**Happy researching! 🎯**

