"""مولّد تلقائياً — مكتبة scheduler لـ APL.

مكتبة scheduler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scheduler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCHEDULER_FUNCS = {
    "ستشيدولير_أساس_جوب_أساس_جوب": "scheduler.base.job.BaseJob",
    "ستشيدولير_أساس_جوب_أساس_جوب_فرق_زمني": "scheduler.base.job.BaseJob.timedelta",
    "ستشيدولير_أساس_جوب_تيمير_جوب_تيمير": "scheduler.base.job_timer.JobTimer",
    "ستشيدولير_أساس_جوب_تيمير_جوب_تيمير_فرق_زمني": "scheduler.base.job_timer.JobTimer.timedelta",
    "ستشيدولير_أساس_جوب_تيمير_جوب_تيمير_كالك_التالي_يكسيك": "scheduler.base.job_timer.JobTimer.calc_next_exec",
    "ستشيدولير_أساس_جوب_وتيل_بريتيفي_فرق_زمني": "scheduler.base.job_util.prettify_timedelta",
    "ستشيدولير_أساس_جوب_وتيل_تشيك_تيمينج_تزينفو": "scheduler.base.job_util.check_timing_tzinfo",
    "ستشيدولير_أساس_جوب_وتيل_تشيك_دوبليكات_يفيكتيف_تيمينجس": "scheduler.base.job_util.check_duplicate_effective_timings",
    "ستشيدولير_أساس_جوب_وتيل_جلب_بيندينج_تيمير": "scheduler.base.job_util.get_pending_timer",
    "ستشيدولير_أساس_جوب_وتيل_سان_تيمينج_أنواع": "scheduler.base.job_util.sane_timing_types",
    "ستشيدولير_أساس_جوب_وتيل_ستاندارديز_تيمينج_فورمات": "scheduler.base.job_util.standardize_timing_format",
    "ستشيدولير_أساس_جوب_وتيل_ضبط_بدء_تشيك_إيقاف_تزينفو": "scheduler.base.job_util.set_start_check_stop_tzinfo",
    "ستشيدولير_أساس_ديفينيتيون_جوب_نوع": "scheduler.base.definition.JobType",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير": "scheduler.base.scheduler.BaseScheduler",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_احذف_جوب": "scheduler.base.scheduler.BaseScheduler.delete_job",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_احذف_جوبس": "scheduler.base.scheduler.BaseScheduler.delete_jobs",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_جلب_جوبس": "scheduler.base.scheduler.BaseScheduler.get_jobs",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ديلي": "scheduler.base.scheduler.BaseScheduler.daily",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_سيكليك": "scheduler.base.scheduler.BaseScheduler.cyclic",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_مينوتيلي": "scheduler.base.scheduler.BaseScheduler.minutely",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_هاورلي": "scheduler.base.scheduler.BaseScheduler.hourly",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ونك": "scheduler.base.scheduler.BaseScheduler.once",
    "ستشيدولير_أساس_ستشيدولير_أساس_ستشيدولير_ويكلي": "scheduler.base.scheduler.BaseScheduler.weekly",
    "ستشيدولير_أساس_ستشيدولير_ديبريكاتيد": "scheduler.base.scheduler.deprecated",
    "ستشيدولير_أساس_ستشيدولير_سيليكت_جوبس_حسب_تاج": "scheduler.base.scheduler.select_jobs_by_tag",
    "ستشيدولير_أساس_ستشيدولير_وتيل_إنشاء_جوب_ينستانك": "scheduler.base.scheduler_util.create_job_instance",
    "ستشيدولير_أساس_ستشيدولير_وتيل_نص_كوتوف": "scheduler.base.scheduler_util.str_cutoff",
    "ستشيدولير_اسينسيو_جوب_جوب": "scheduler.asyncio.job.Job",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير": "scheduler.asyncio.scheduler.Scheduler",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_احذف_جوب": "scheduler.asyncio.scheduler.Scheduler.delete_job",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_احذف_جوبس": "scheduler.asyncio.scheduler.Scheduler.delete_jobs",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_جلب_جوبس": "scheduler.asyncio.scheduler.Scheduler.get_jobs",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_ديلي": "scheduler.asyncio.scheduler.Scheduler.daily",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_سيكليك": "scheduler.asyncio.scheduler.Scheduler.cyclic",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_مينوتيلي": "scheduler.asyncio.scheduler.Scheduler.minutely",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_هاورلي": "scheduler.asyncio.scheduler.Scheduler.hourly",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_ونك": "scheduler.asyncio.scheduler.Scheduler.once",
    "ستشيدولير_اسينسيو_ستشيدولير_ستشيدولير_ويكلي": "scheduler.asyncio.scheduler.Scheduler.weekly",
    "ستشيدولير_بريوريتيزاتيون_عشوائي_بريوريتي_فونكتيون": "scheduler.prioritization.random_priority_function",
    "ستشيدولير_بريوريتيزاتيون_كونستانت_ويغت_بريوريتيزاتيون": "scheduler.prioritization.constant_weight_prioritization",
    "ستشيدولير_بريوريتيزاتيون_لينير_بريوريتي_فونكتيون": "scheduler.prioritization.linear_priority_function",
    "ستشيدولير_تريجير_كور_تويسدي": "scheduler.trigger.core.Tuesday",
    "ستشيدولير_تريجير_كور_ثورسدي": "scheduler.trigger.core.Thursday",
    "ستشيدولير_تريجير_كور_ساتوردي": "scheduler.trigger.core.Saturday",
    "ستشيدولير_تريجير_كور_سوندي": "scheduler.trigger.core.Sunday",
    "ستشيدولير_تريجير_كور_فريدي": "scheduler.trigger.core.Friday",
    "ستشيدولير_تريجير_كور_موندي": "scheduler.trigger.core.Monday",
    "ستشيدولير_تريجير_كور_ويدنيسدي": "scheduler.trigger.core.Wednesday",
    "ستشيدولير_تريجير_كور_ويكدي": "scheduler.trigger.core.Weekday",
    "ستشيدولير_تريجير_كور_ويكدي_2": "scheduler.trigger.core.weekday",
    "ستشيدولير_ثريدينج_جوب_جوب": "scheduler.threading.job.Job",
    "ستشيدولير_ثريدينج_جوب_جوب_فرق_زمني": "scheduler.threading.job.Job.timedelta",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير": "scheduler.threading.scheduler.Scheduler",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_احذف_جوب": "scheduler.threading.scheduler.Scheduler.delete_job",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_احذف_جوبس": "scheduler.threading.scheduler.Scheduler.delete_jobs",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_جلب_جوبس": "scheduler.threading.scheduler.Scheduler.get_jobs",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_ديلي": "scheduler.threading.scheduler.Scheduler.daily",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_سيكليك": "scheduler.threading.scheduler.Scheduler.cyclic",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_مينوتيلي": "scheduler.threading.scheduler.Scheduler.minutely",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_هاورلي": "scheduler.threading.scheduler.Scheduler.hourly",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_ونك": "scheduler.threading.scheduler.Scheduler.once",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_ويكلي": "scheduler.threading.scheduler.Scheduler.weekly",
    "ستشيدولير_ثريدينج_ستشيدولير_ستشيدولير_يكسيك_جوبس": "scheduler.threading.scheduler.Scheduler.exec_jobs",
    "ستشيدولير_خطأ_ستشيدولير_خطأ": "scheduler.error.SchedulerError",
    "ستشيدولير_وتيل_أيام_إلى_ويكدي": "scheduler.util.days_to_weekday",
    "ستشيدولير_وتيل_ار_تيميس_فريد": "scheduler.util.are_times_unique",
    "ستشيدولير_وتيل_ار_ويكدي_تيميس_فريد": "scheduler.util.are_weekday_times_unique",
    "ستشيدولير_وتيل_التالي_ديلي_وكورينك": "scheduler.util.next_daily_occurrence",
    "ستشيدولير_وتيل_التالي_مينوتيلي_وكورينك": "scheduler.util.next_minutely_occurrence",
    "ستشيدولير_وتيل_التالي_هاورلي_وكورينك": "scheduler.util.next_hourly_occurrence",
    "ستشيدولير_وتيل_التالي_ويكدي_وقت_وكورينك": "scheduler.util.next_weekday_time_occurrence",
}

SCHEDULER_CONSTS = {
    "ستشيدولير_أساس_جوب_وتيل_START_STOP_ERROR": "scheduler.base.job_util.START_STOP_ERROR",
    "ستشيدولير_أساس_جوب_وتيل_TZ_ERROR_MSG": "scheduler.base.job_util.TZ_ERROR_MSG",
    "ستشيدولير_أساس_جوب_وتيل_دوبليكات_يفيكتيف_TIME": "scheduler.base.job_util.DUPLICATE_EFFECTIVE_TIME",
    "ستشيدولير_أساس_ديفينيتيون_DAILY_TYPE_ERROR_MSG": "scheduler.base.definition.DAILY_TYPE_ERROR_MSG",
    "ستشيدولير_أساس_ديفينيتيون_سيكليك_TYPE_ERROR_MSG": "scheduler.base.definition.CYCLIC_TYPE_ERROR_MSG",
    "ستشيدولير_أساس_ديفينيتيون_مينوتيلي_TYPE_ERROR_MSG": "scheduler.base.definition.MINUTELY_TYPE_ERROR_MSG",
    "ستشيدولير_أساس_ديفينيتيون_هاورلي_TYPE_ERROR_MSG": "scheduler.base.definition.HOURLY_TYPE_ERROR_MSG",
    "ستشيدولير_أساس_ديفينيتيون_ويكلي_TYPE_ERROR_MSG": "scheduler.base.definition.WEEKLY_TYPE_ERROR_MSG",
    "ستشيدولير_اسينسيو_ستشيدولير_DAILY_TYPE_ERROR_MSG": "scheduler.asyncio.scheduler.DAILY_TYPE_ERROR_MSG",
    "ستشيدولير_اسينسيو_ستشيدولير_ONCE_TYPE_ERROR_MSG": "scheduler.asyncio.scheduler.ONCE_TYPE_ERROR_MSG",
    "ستشيدولير_اسينسيو_ستشيدولير_سيكليك_TYPE_ERROR_MSG": "scheduler.asyncio.scheduler.CYCLIC_TYPE_ERROR_MSG",
    "ستشيدولير_اسينسيو_ستشيدولير_مينوتيلي_TYPE_ERROR_MSG": "scheduler.asyncio.scheduler.MINUTELY_TYPE_ERROR_MSG",
    "ستشيدولير_اسينسيو_ستشيدولير_هاورلي_TYPE_ERROR_MSG": "scheduler.asyncio.scheduler.HOURLY_TYPE_ERROR_MSG",
    "ستشيدولير_اسينسيو_ستشيدولير_ويكلي_TYPE_ERROR_MSG": "scheduler.asyncio.scheduler.WEEKLY_TYPE_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_DAILY_TYPE_ERROR_MSG": "scheduler.threading.scheduler.DAILY_TYPE_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_ONCE_TYPE_ERROR_MSG": "scheduler.threading.scheduler.ONCE_TYPE_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_TZ_ERROR_MSG": "scheduler.threading.scheduler.TZ_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_سيكليك_TYPE_ERROR_MSG": "scheduler.threading.scheduler.CYCLIC_TYPE_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_مينوتيلي_TYPE_ERROR_MSG": "scheduler.threading.scheduler.MINUTELY_TYPE_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_هاورلي_TYPE_ERROR_MSG": "scheduler.threading.scheduler.HOURLY_TYPE_ERROR_MSG",
    "ستشيدولير_ثريدينج_ستشيدولير_ويكلي_TYPE_ERROR_MSG": "scheduler.threading.scheduler.WEEKLY_TYPE_ERROR_MSG",
    "ستشيدولير_ميساج_DAILY_TYPE_ERROR_MSG": "scheduler.message.DAILY_TYPE_ERROR_MSG",
    "ستشيدولير_ميساج_ONCE_TYPE_ERROR_MSG": "scheduler.message.ONCE_TYPE_ERROR_MSG",
    "ستشيدولير_ميساج_START_STOP_ERROR": "scheduler.message.START_STOP_ERROR",
    "ستشيدولير_ميساج_TZ_ERROR_MSG": "scheduler.message.TZ_ERROR_MSG",
    "ستشيدولير_ميساج_دوبليكات_يفيكتيف_TIME": "scheduler.message.DUPLICATE_EFFECTIVE_TIME",
    "ستشيدولير_ميساج_سيكليك_TYPE_ERROR_MSG": "scheduler.message.CYCLIC_TYPE_ERROR_MSG",
    "ستشيدولير_ميساج_مينوتيلي_TYPE_ERROR_MSG": "scheduler.message.MINUTELY_TYPE_ERROR_MSG",
    "ستشيدولير_ميساج_هاورلي_TYPE_ERROR_MSG": "scheduler.message.HOURLY_TYPE_ERROR_MSG",
    "ستشيدولير_ميساج_ويكلي_TYPE_ERROR_MSG": "scheduler.message.WEEKLY_TYPE_ERROR_MSG",
}

IMPORT_MODULES = ['scheduler', 'scheduler.asyncio.job', 'scheduler.asyncio.scheduler', 'scheduler.base.definition', 'scheduler.base.job', 'scheduler.base.job_timer', 'scheduler.base.job_util', 'scheduler.base.scheduler', 'scheduler.base.scheduler_util', 'scheduler.error', 'scheduler.message', 'scheduler.prioritization', 'scheduler.threading.job', 'scheduler.threading.scheduler', 'scheduler.trigger.core', 'scheduler.util']
IMPORT_CHECK = r"(?<![\w.])(?:scheduler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCHEDULER_HELP = [
    "# scheduler - مكتبة scheduler للغة APL",
]

_SCHEDULER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scheduler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCHEDULER_CONSTS:
        return SCHEDULER_CONSTS[word]
    if word in SCHEDULER_FUNCS:
        return SCHEDULER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCHEDULER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCHEDULER_TOKEN.sub(_scheduler_replace, text)
