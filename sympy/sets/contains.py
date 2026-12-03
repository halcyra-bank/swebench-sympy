from sympy.core import S
from sympy.core.relational import Eq, Ne
from sympy.logic.boolalg import BooleanFunction
from sympy.utilities.misc import func_name
from .sets import Set


class Contains(BooleanFunction):
    """
    Asserts that x is an element of the set S.

    Examples
    ========

    >>> from sympy import Symbol, Integer, S, Contains
    >>> Contains(Integer(2), S.Integers)
    True
    >>> Contains(Integer(-2), S.Naturals)
    False
    >>> i = Symbol('i', integer=True)
    >>> Contains(i, S.Naturals)
    Contains(i, Naturals)

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Element_%28mathematics%29
    """
    @classmethod
    def eval(cls, x, s):

        if not isinstance(s, Set):
            raise TypeError('expecting Set, not %s' % func_name(s))

        ret = s.contains(x)
        if not isinstance(ret, Contains) and (
                ret in (S.true, S.false) or isinstance(ret, Set)):
            return ret

    @property
    def binary_symbols(self):
        return set().union(*[i.binary_symbols
            for i in self.args[1].args
            if i.is_Boolean or i.is_Symbol or
            isinstance(i, (Eq, Ne))])

    def as_set(self):
        # Contains is a Boolean (not a Set). Delegate to Boolean.as_set which
        # will call _eval_as_set for the univariate case.
        return super().as_set()

    def _eval_as_set(self):
        """
        Return the set of (real) values of the free symbol for which this
        membership predicate is true.

        Notes
        =====
        For the common univariate case ``Contains(x, S)`` where the set ``S``
        does not depend on ``x``, this returns ``S ∩ Reals``.

        For more complicated cases (e.g. ``Contains(x**2, Interval(0, 1))`` or
        sets depending on ``x``), this returns a ``ConditionSet``.
        """
        from sympy.sets.conditionset import ConditionSet

        element, s = self.args
        syms = self.free_symbols
        assert len(syms) == 1  # Boolean.as_set ensures univariate usage
        x = next(iter(syms))

        # If the membership is directly about the free symbol and the set is
        # independent of that symbol, the solution set is just that set
        # restricted to the reals (as_set is defined over the real domain).
        if element == x and x not in getattr(s, 'free_symbols', set()):
            return s.intersect(S.Reals)

        # Otherwise, represent the solution set symbolically.
        return ConditionSet(x, self, S.Reals)
