Last updated: 2026-12-07

# مكتبة scheduler للغة APL

مكتبة scheduler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scheduler`.

## التثبيت

```
عمار مكتبة تحميل scheduler
```

أو من داخل مشروعك:

```apl
استورد scheduler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scheduler`، فلازم تكون متسطبة:

```
pip install scheduler
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 71، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستشيدولير_أساس_جوب_أساس_جوب` | `scheduler.base.job.BaseJob` | دالة |
| `ستشيدولير_أساس_جوب_أساس_جوب_فرق_زمني` | `scheduler.base.job.BaseJob.timedelta` | دالة |
| `ستشيدولير_أساس_جوب_تيمير_جوب_تيمير` | `scheduler.base.job_timer.JobTimer` | دالة |
| `ستشيدولير_أساس_جوب_تيمير_جوب_تيمير_فرق_زمني` | `scheduler.base.job_timer.JobTimer.timedelta` | دالة |
| `ستشيدولير_أساس_جوب_تيمير_جوب_تيمير_كالك_التالي_يكسيك` | `scheduler.base.job_timer.JobTimer.calc_next_exec` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_بريتيفي_فرق_زمني` | `scheduler.base.job_util.prettify_timedelta` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_تشيك_تيمينج_تزينفو` | `scheduler.base.job_util.check_timing_tzinfo` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_تشيك_دوبليكات_يفيكتيف_تيمينجس` | `scheduler.base.job_util.check_duplicate_effective_timings` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_جلب_بيندينج_تيمير` | `scheduler.base.job_util.get_pending_timer` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_سان_تيمينج_أنواع` | `scheduler.base.job_util.sane_timing_types` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_ستاندارديز_تيمينج_فورمات` | `scheduler.base.job_util.standardize_timing_format` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_ضبط_بدء_تشيك_إيقاف_تزينفو` | `scheduler.base.job_util.set_start_check_stop_tzinfo` | دالة |
| `ستشيدولير_أساس_ديفينيتيون_جوب_نوع` | `scheduler.base.definition.JobType` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير` | `scheduler.base.scheduler.BaseScheduler` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_احذف_جوب` | `scheduler.base.scheduler.BaseScheduler.delete_job` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_احذف_جوبس` | `scheduler.base.scheduler.BaseScheduler.delete_jobs` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_جلب_جوبس` | `scheduler.base.scheduler.BaseScheduler.get_jobs` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ديلي` | `scheduler.base.scheduler.BaseScheduler.daily` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_سيكليك` | `scheduler.base.scheduler.BaseScheduler.cyclic` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_مينوتيلي` | `scheduler.base.scheduler.BaseScheduler.minutely` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_هاورلي` | `scheduler.base.scheduler.BaseScheduler.hourly` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ونك` | `scheduler.base.scheduler.BaseScheduler.once` | دالة |
| `ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ويكلي` | `scheduler.base.scheduler.BaseScheduler.weekly` | دالة |
| `ستشيدولير_أساس_ستشيدولير_ديبريكاتيد` | `scheduler.base.scheduler.deprecated` | دالة |
| `ستشيدولير_أساس_ستشيدولير_سيليكت_جوبس_حسب_تاج` | `scheduler.base.scheduler.select_jobs_by_tag` | دالة |
| `ستشيدولير_أساس_ستشيدولير_وتيل_إنشاء_جوب_ينستانك` | `scheduler.base.scheduler_util.create_job_instance` | دالة |
| `ستشيدولير_أساس_ستشيدولير_وتيل_نص_كوتوف` | `scheduler.base.scheduler_util.str_cutoff` | دالة |
| `ستشيدولير_اسينسيو_جوب_جوب` | `scheduler.asyncio.job.Job` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير` | `scheduler.asyncio.scheduler.Scheduler` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_احذف_جوب` | `scheduler.asyncio.scheduler.Scheduler.delete_job` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_احذف_جوبس` | `scheduler.asyncio.scheduler.Scheduler.delete_jobs` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_جلب_جوبس` | `scheduler.asyncio.scheduler.Scheduler.get_jobs` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_ديلي` | `scheduler.asyncio.scheduler.Scheduler.daily` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_سيكليك` | `scheduler.asyncio.scheduler.Scheduler.cyclic` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_مينوتيلي` | `scheduler.asyncio.scheduler.Scheduler.minutely` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_هاورلي` | `scheduler.asyncio.scheduler.Scheduler.hourly` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_ونك` | `scheduler.asyncio.scheduler.Scheduler.once` | دالة |
| `ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_ويكلي` | `scheduler.asyncio.scheduler.Scheduler.weekly` | دالة |
| `ستشيدولير_بريوريتيزاتيون_عشوائي_بريوريتي_فونكتيون` | `scheduler.prioritization.random_priority_function` | دالة |
| `ستشيدولير_بريوريتيزاتيون_كونستانت_ويغت_بريوريتيزاتيون` | `scheduler.prioritization.constant_weight_prioritization` | دالة |
| `ستشيدولير_بريوريتيزاتيون_لينير_بريوريتي_فونكتيون` | `scheduler.prioritization.linear_priority_function` | دالة |
| `ستشيدولير_تريجير_كور_تويسدي` | `scheduler.trigger.core.Tuesday` | دالة |
| `ستشيدولير_تريجير_كور_ثورسدي` | `scheduler.trigger.core.Thursday` | دالة |
| `ستشيدولير_تريجير_كور_ساتوردي` | `scheduler.trigger.core.Saturday` | دالة |
| `ستشيدولير_تريجير_كور_سوندي` | `scheduler.trigger.core.Sunday` | دالة |
| `ستشيدولير_تريجير_كور_فريدي` | `scheduler.trigger.core.Friday` | دالة |
| `ستشيدولير_تريجير_كور_موندي` | `scheduler.trigger.core.Monday` | دالة |
| `ستشيدولير_تريجير_كور_ويدنيسدي` | `scheduler.trigger.core.Wednesday` | دالة |
| `ستشيدولير_تريجير_كور_ويكدي` | `scheduler.trigger.core.Weekday` | دالة |
| `ستشيدولير_تريجير_كور_ويكدي_2` | `scheduler.trigger.core.weekday` | دالة |
| `ستشيدولير_ثريدينج_جوب_جوب` | `scheduler.threading.job.Job` | دالة |
| `ستشيدولير_ثريدينج_جوب_جوب_فرق_زمني` | `scheduler.threading.job.Job.timedelta` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير` | `scheduler.threading.scheduler.Scheduler` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_احذف_جوب` | `scheduler.threading.scheduler.Scheduler.delete_job` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_احذف_جوبس` | `scheduler.threading.scheduler.Scheduler.delete_jobs` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_جلب_جوبس` | `scheduler.threading.scheduler.Scheduler.get_jobs` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_ديلي` | `scheduler.threading.scheduler.Scheduler.daily` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_سيكليك` | `scheduler.threading.scheduler.Scheduler.cyclic` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_مينوتيلي` | `scheduler.threading.scheduler.Scheduler.minutely` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_هاورلي` | `scheduler.threading.scheduler.Scheduler.hourly` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_ونك` | `scheduler.threading.scheduler.Scheduler.once` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_ويكلي` | `scheduler.threading.scheduler.Scheduler.weekly` | دالة |
| `ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_يكسيك_جوبس` | `scheduler.threading.scheduler.Scheduler.exec_jobs` | دالة |
| `ستشيدولير_خطأ_ستشيدولير_خطأ` | `scheduler.error.SchedulerError` | دالة |
| `ستشيدولير_وتيل_أيام_إلى_ويكدي` | `scheduler.util.days_to_weekday` | دالة |
| `ستشيدولير_وتيل_ار_تيميس_فريد` | `scheduler.util.are_times_unique` | دالة |
| `ستشيدولير_وتيل_ار_ويكدي_تيميس_فريد` | `scheduler.util.are_weekday_times_unique` | دالة |
| `ستشيدولير_وتيل_التالي_ديلي_وكورينك` | `scheduler.util.next_daily_occurrence` | دالة |
| `ستشيدولير_وتيل_التالي_مينوتيلي_وكورينك` | `scheduler.util.next_minutely_occurrence` | دالة |
| `ستشيدولير_وتيل_التالي_هاورلي_وكورينك` | `scheduler.util.next_hourly_occurrence` | دالة |
| `ستشيدولير_وتيل_التالي_ويكدي_وقت_وكورينك` | `scheduler.util.next_weekday_time_occurrence` | دالة |
| `ستشيدولير_أساس_جوب_وتيل_START_STOP_ERROR` | `scheduler.base.job_util.START_STOP_ERROR` | ثابت |
| `ستشيدولير_أساس_جوب_وتيل_TZ_ERROR_MSG` | `scheduler.base.job_util.TZ_ERROR_MSG` | ثابت |
| `ستشيدولير_أساس_جوب_وتيل_دوبليكات_يفيكتيف_TIME` | `scheduler.base.job_util.DUPLICATE_EFFECTIVE_TIME` | ثابت |
| `ستشيدولير_أساس_ديفينيتيون_DAILY_TYPE_ERROR_MSG` | `scheduler.base.definition.DAILY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_أساس_ديفينيتيون_سيكليك_TYPE_ERROR_MSG` | `scheduler.base.definition.CYCLIC_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_أساس_ديفينيتيون_مينوتيلي_TYPE_ERROR_MSG` | `scheduler.base.definition.MINUTELY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_أساس_ديفينيتيون_هاورلي_TYPE_ERROR_MSG` | `scheduler.base.definition.HOURLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_أساس_ديفينيتيون_ويكلي_TYPE_ERROR_MSG` | `scheduler.base.definition.WEEKLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_اسينسيو_ستشيدولير_DAILY_TYPE_ERROR_MSG` | `scheduler.asyncio.scheduler.DAILY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_اسينسيو_ستشيدولير_ONCE_TYPE_ERROR_MSG` | `scheduler.asyncio.scheduler.ONCE_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_اسينسيو_ستشيدولير_سيكليك_TYPE_ERROR_MSG` | `scheduler.asyncio.scheduler.CYCLIC_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_اسينسيو_ستشيدولير_مينوتيلي_TYPE_ERROR_MSG` | `scheduler.asyncio.scheduler.MINUTELY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_اسينسيو_ستشيدولير_هاورلي_TYPE_ERROR_MSG` | `scheduler.asyncio.scheduler.HOURLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_اسينسيو_ستشيدولير_ويكلي_TYPE_ERROR_MSG` | `scheduler.asyncio.scheduler.WEEKLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_DAILY_TYPE_ERROR_MSG` | `scheduler.threading.scheduler.DAILY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_ONCE_TYPE_ERROR_MSG` | `scheduler.threading.scheduler.ONCE_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_TZ_ERROR_MSG` | `scheduler.threading.scheduler.TZ_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_سيكليك_TYPE_ERROR_MSG` | `scheduler.threading.scheduler.CYCLIC_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_مينوتيلي_TYPE_ERROR_MSG` | `scheduler.threading.scheduler.MINUTELY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_هاورلي_TYPE_ERROR_MSG` | `scheduler.threading.scheduler.HOURLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ثريدينج_ستشيدولير_ويكلي_TYPE_ERROR_MSG` | `scheduler.threading.scheduler.WEEKLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_DAILY_TYPE_ERROR_MSG` | `scheduler.message.DAILY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_ONCE_TYPE_ERROR_MSG` | `scheduler.message.ONCE_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_START_STOP_ERROR` | `scheduler.message.START_STOP_ERROR` | ثابت |
| `ستشيدولير_ميساج_TZ_ERROR_MSG` | `scheduler.message.TZ_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_دوبليكات_يفيكتيف_TIME` | `scheduler.message.DUPLICATE_EFFECTIVE_TIME` | ثابت |
| `ستشيدولير_ميساج_سيكليك_TYPE_ERROR_MSG` | `scheduler.message.CYCLIC_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_مينوتيلي_TYPE_ERROR_MSG` | `scheduler.message.MINUTELY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_هاورلي_TYPE_ERROR_MSG` | `scheduler.message.HOURLY_TYPE_ERROR_MSG` | ثابت |
| `ستشيدولير_ميساج_ويكلي_TYPE_ERROR_MSG` | `scheduler.message.WEEKLY_TYPE_ERROR_MSG` | ثابت |
