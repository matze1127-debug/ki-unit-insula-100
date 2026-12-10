<?php defined('BASEPATH') or exit('No direct script access allowed');
/** KI-Unit CLI-only setup. Removed before Apache starts. */
class Kiunitbootstrap extends EA_Controller
{
    public function __construct()
    {
        if (!is_cli()) {exit('CLI only');}
        parent::__construct();
        $this->load->library('instance');
        $this->load->model('admins_model');
        $this->load->model('settings_model');
    }
    public function index(): void
    {
        if ($this->db->table_exists('users') && $this->db->count_all('users')>0) {
            echo "Existing Easy!Appointments users and settings preserved.\n";
            return;
        }
        if (!filter_var(getenv('KIUNIT_ADMIN_EMAIL'),FILTER_VALIDATE_EMAIL) || !getenv('KIUNIT_ADMIN_PASSWORD')) {throw new RuntimeException('First administrator configuration missing.');}
        $this->instance->migrate();
        $this->db->trans_begin();
        try {
            $this->admins_model->save([
                'first_name'=>getenv('KIUNIT_ADMIN_FIRST_NAME'),'last_name'=>getenv('KIUNIT_ADMIN_LAST_NAME'),
                'email'=>getenv('KIUNIT_ADMIN_EMAIL'),'phone_number'=>'',
                'language'=>getenv('LANGUAGE'),'timezone'=>getenv('TZ'),
                'settings'=>['username'=>getenv('KIUNIT_ADMIN_USERNAME'),'password'=>getenv('KIUNIT_ADMIN_PASSWORD'),'notifications'=>false,'calendar_view'=>CALENDAR_VIEW_DEFAULT],
            ]);
            setting(['company_name'=>getenv('KIUNIT_COMPANY_NAME'),'company_email'=>getenv('KIUNIT_ADMIN_EMAIL'),'company_link'=>getenv('BASE_URL'),'default_timezone'=>getenv('TZ')]);
            if ($this->db->trans_status()===false) {throw new RuntimeException('Could not commit initial configuration.');}
            $this->db->trans_commit();
            echo "Easy!Appointments first administrator created; no demo contacts or providers seeded.\n";
        } catch (Throwable $e) {$this->db->trans_rollback();throw $e;}
    }
}
