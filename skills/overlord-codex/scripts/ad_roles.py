"""List unique role owners for explicit unmet task keys. Never launches agents."""
import sys
routes = {'account_coordination': 'ad_account', 'creative_direction': 'ad_creative', 'positioning': 'ad_product_strategy', 'offer_strategy': 'ad_product_strategy', 'campaign_plan': 'ad_campaign_strategy', 'channel_strategy': 'ad_campaign_strategy', 'customer_research': 'ad_customer', 'competitor_analysis': 'ad_competitors', 'art_direction': 'ad_art', 'logo': 'ad_brand_design', 'business_card': 'ad_brand_design', 'brand_guide': 'ad_brand_design', 'flyer': 'ad_campaign_design', 'ad_graphic': 'ad_campaign_design', 'social_graphic': 'ad_campaign_design', 'tagline': 'ad_brand_copy', 'naming': 'ad_brand_copy', 'tone': 'ad_brand_copy', 'script': 'ad_brand_copy', 'headline': 'ad_sales_copy', 'sales_copy': 'ad_sales_copy', 'cta': 'ad_sales_copy', 'email_copy': 'ad_sales_copy', 'website': 'ad_web', 'landing_page': 'ad_web', 'video': 'ad_video', 'edit': 'ad_video', 'captions': 'ad_video', 'proofread': 'ad_editor', 'preflight': 'ad_editor', 'measurement': 'ad_analytics', 'results': 'ad_analytics', 'media_plan': 'ad_media', 'paid_budget': 'ad_media', 'social_calendar': 'ad_social', 'community_draft': 'ad_social', 'segmentation': 'ad_crm', 'automation_plan': 'ad_crm', 'seo': 'ad_seo', 'search_intent': 'ad_seo', 'retouch': 'ad_photo', 'product_photo': 'ad_photo', 'animation': 'ad_motion', 'animated_logo': 'ad_motion', 'packaging': 'ad_packaging', 'label': 'ad_packaging', 'storefront': 'ad_commerce', 'checkout': 'ad_commerce'}
def plan(tasks):
    return list(dict.fromkeys(routes[t] for t in tasks))
if __name__ == "__main__":
    try:
        print(*plan(sys.argv[1:]), sep="\n")
    except KeyError as e:
        sys.exit("Unknown task key: "+str(e))
