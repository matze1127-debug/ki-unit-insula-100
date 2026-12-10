<?php
require '/var/www/html/vendor/autoload.php';
$app=require '/var/www/html/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();
$users=App\Models\User::count();
$settings=App\Models\Setting::count();
if ($users>0 && $settings>0) {echo "Existing Snipe-IT installation preserved.\n";exit(0);}
if ($users>0 || $settings>0) {fwrite(STDERR,"Partial Snipe-IT setup found; refusing to replace existing data.\n");exit(1);}
if (!filter_var(getenv('KIUNIT_ADMIN_EMAIL'),FILTER_VALIDATE_EMAIL) || !getenv('KIUNIT_ADMIN_PASSWORD')) {fwrite(STDERR,"First administrator email or generated credential is missing.\n");exit(1);}
Illuminate\Support\Facades\DB::transaction(function () {
    $user=new App\Models\User;
    $user->first_name=getenv('KIUNIT_ADMIN_FIRST_NAME');
    $user->last_name=getenv('KIUNIT_ADMIN_LAST_NAME');
    $user->username=getenv('KIUNIT_ADMIN_USERNAME');
    $user->email=getenv('KIUNIT_ADMIN_EMAIL');
    $user->password=bcrypt(getenv('KIUNIT_ADMIN_PASSWORD'));
    $user->activated=1;
    $user->permissions=json_encode(['superuser'=>1]);
    $setting=new App\Models\Setting;
    $setting->site_name=getenv('KIUNIT_SITE_NAME');
    $setting->alert_email=getenv('KIUNIT_ADMIN_EMAIL');
    $setting->alerts_enabled=1;
    $setting->brand=1;
    $setting->pwd_secure_min=12;
    $setting->locale=getenv('APP_LOCALE');
    $setting->default_currency='EUR';
    $setting->full_multiple_companies_support=0;
    $setting->link_light_color='#296282';
    $setting->link_dark_color='#296282';
    $setting->nav_link_color='#FFFFFF';
    $setting->next_auto_tag_base=1;
    $setting->auto_increment_assets=0;
    $setting->zerofill_count=0;
    if (!$user->isValid() || !$setting->isValid()) {throw new RuntimeException('Invalid first-user or site settings; correct the configured names, email and username.');}
    if (!$user->save()) {throw new RuntimeException('Could not save first administrator.');}
    $setting->created_by=$user->id;
    if (!$setting->save()) {throw new RuntimeException('Could not save initial settings.');}
});
echo "Snipe-IT first administrator and settings created.\n";
