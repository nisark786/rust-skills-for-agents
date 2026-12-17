pub struct Principal {
    pub tenant: u64,
    pub can_edit: bool,
    pub active: bool,
}

pub fn may_edit(actor: Option<&Principal>, tenant: u64) -> bool {
    actor.is_some_and(|p| p.active && p.can_edit && p.tenant == tenant)
}
